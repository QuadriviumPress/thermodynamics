"""Convert PyMuPDF character runs from the source PDF into Markdown + LaTeX.

The thermodynamics PDF uses ``LinLibertine`` for body text and
``LibertinusT1Math`` for mathematics.  Unicode Mathematical Alphanumeric Symbols
(U+1D400..U+1D7FF) carry variables; time derivatives use U+0307 (combining dot
above) as a separate glyph before the base letter.  Superscripts and subscripts
carry no structural markup — they are ordinary characters at a smaller size and
shifted baseline.

This module rebuilds that structure from character geometry.
"""

from __future__ import annotations

import re
from functools import partial
import pdf_equations
from pdf_math import LineRenderer, MATH_WORDS, char_to_latex as _char_to_latex

# --------------------------------------------------------------------------
# font classification
# --------------------------------------------------------------------------

#: fonts used by the book's body text
TEXT_FONTS = {
    "LinLibertine",
    "LinLibertineB",
    "LinLibertineI",
    "LinLibertineSlanted",
    "LinLibertineBI",
    "LinLibertineRB",
    "LinLibertineRI",
    "LinLibertineRBI",
    # legacy names from other QuadriviumPress titles
    "TeXGyrePagellaX-Regular",
    "TeXGyrePagellaX-Bold",
    "TeXGyrePagellaX-Italic",
    "TeXGyrePagellaX-BoldItal",
    "TeXGyrePagella-Regular",
    "TeXGyrePagella-Italic",
    "TeXGyreHeros-Regular",
    "TeXGyreHeros-Bold",
}

#: fonts that only ever carry mathematics
MATH_FONTS = {
    "LibertinusT1Math",
    "LibertinusSansMath",
    "NewPXMI",
    "NewPXMI_gnu",
    "pxmiaX",
    "pxsys",
    "txexs",
    "Cmmi10",
    "Cmr10",
    "wasy9",
    "Symbol",
}

#: typewriter font, used for URLs and file paths; never mathematics
MONO_FONTS = {"BeraSansMono-Roman"}

#: glyph fonts used only to draw the margin's information/caution symbols
ICON_FONTS = {"CalistoMT-BoldItalic", "MSAM10", "txsya"}

#: fonts that only appear *inside* figures (matplotlib, screenshots, logos)
FIGURE_FONTS = {
    "BitstreamVeraSans-Roman",
    "MyriadPro-Regular",
    "MyriadPro-Bold",
    "MyriadPro-Semibold",
    "MyriadPro-It",
    "ArialMT",
    "Arial-BoldMT",
    "Arial-ItalicMT",
    "Arial-Black,Bold",
    "ArialNarrow-Bold",
    "ArialNarrow-Italic",
    "ACaslonPro-Semibold",
    "NewsGothicMT",
    "NewsGothicMT-Bold",
    "CalistoMT-BoldItalic",
    "CopperplateGothic-Light",
}


def font_class(font: str) -> str:
    if font in ICON_FONTS:
        return "icon"
    if font in MONO_FONTS:
        return "mono"
    if font in MATH_FONTS:
        return "math"
    if font in FIGURE_FONTS:
        return "figure"
    if font in TEXT_FONTS:
        return "text"
    # unknown fonts default to text so nothing is silently dropped
    return "text"


# --------------------------------------------------------------------------
# Unicode math alphanumerics -> LaTeX
# --------------------------------------------------------------------------

SYMBOL_MAP = {
    "×": r"\times", "·": r"\cdot", "−": "-", "–": "--", "—": "---",
    "∼": r"\sim", "≈": r"\approx", "≡": r"\equiv", "≠": r"\neq",
    "≤": r"\le", "≥": r"\ge", "≪": r"\ll", "≫": r"\gg",
    "→": r"\rightarrow", "←": r"\leftarrow", "⇒": r"\Rightarrow",
    "↔": r"\leftrightarrow", "∝": r"\propto", "∞": r"\infty",
    "±": r"\pm", "∓": r"\mp", "÷": r"\div", "√": r"\sqrt",
    "∫": r"\int", "∑": r"\sum", "∏": r"\prod", "∂": r"\partial",
    "∇": r"\nabla", "∈": r"\in", "∘": r"\circ", "◦": r"\circ",
    "°": r"\circ", "⊕": r"\oplus", "⊙": r"\odot", "♂": r"\mars",
    "ℎ": "h", "ℓ": r"\ell", "ℏ": r"\hbar", "µ": r"\mu", "μ": r"\mu",
    "Δ": r"\Delta", "Σ": r"\Sigma", "Ξ": r"\Xi", "Γ": r"\Gamma",
    "Π": r"\Pi", "Θ": r"\Theta", "Υ": r"\Upsilon", "Φ": r"\Phi",
    "Λ": r"\Lambda", "Ψ": r"\Psi", "Ω": r"\Omega",
    "α": r"\alpha", "β": r"\beta", "γ": r"\gamma", "δ": r"\delta",
    "ε": r"\epsilon", "ζ": r"\zeta", "η": r"\eta", "θ": r"\theta",
    "λ": r"\lambda", "ν": r"\nu", "ξ": r"\xi", "π": r"\pi", "ρ": r"\rho",
    "σ": r"\sigma", "τ": r"\tau", "φ": r"\phi", "χ": r"\chi",
    "ψ": r"\psi", "ω": r"\omega",
    "⟨": r"\langle", "⟩": r"\rangle", "‖": r"\|",
    "′": "'", "″": "''",
    "▶": r"\blacktriangleright", "✓": r"\checkmark",
    "\u0010": "(", "\u0011": ")", "\u0012": "[", "\u0013": "]",
    "\u0000": "(", "\u0001": ")",
}

char_to_latex = partial(_char_to_latex, symbols=SYMBOL_MAP)


# --------------------------------------------------------------------------
# multi-letter operator names that should be typeset upright
# --------------------------------------------------------------------------

_OPNAMES = ["ln", "log", "exp", "sin", "cos", "tan", "max", "min", "arctan"]


def _tidy_math(s: str) -> str:
    """Cosmetic clean-up of a generated math fragment."""
    s = s.replace("\u2009", r"\,").replace("\u2005", r"\,").replace("\u200a", "")
    s = re.sub(r"\s+", " ", s).strip()
    # upright operator names
    for op in _OPNAMES:
        s = re.sub(rf"(?<![\\A-Za-z]){op}(?![A-Za-z])", "\\\\" + op + " ", s)
    s = re.sub(r"\\(ln|log|exp|sin|cos|tan|max|min|arctan)\s+", r"\\\1 ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = s.replace(" }", "}")
    # Attach a bare combining-dot command to the next single token only.
    # Do not swallow multi-letter TeX macros such as \frac (that produced
    # the bogus form \dot{\frac}{num}{den} throughout the book).
    s = re.sub(r"\\dot\{\}\s*(\\[A-Za-z]+|[A-Za-z])(?![A-Za-z])", r"\\dot{\1}", s)
    # Repair any \dot{\frac}{num}{den} that already slipped through.
    def _fix_dot_frac(m: re.Match[str]) -> str:
        num, den = m.group(1), m.group(2)

        def dotted(x: str) -> str:
            x = x.strip()
            if x.startswith(r"\dot{"):
                return x
            tok = re.match(r"^(\\[A-Za-z]+|[A-Za-z])(.*)$", x)
            if tok:
                return r"\dot{" + tok.group(1) + "}" + tok.group(2)
            return r"\dot{" + x + "}"

        den_bare = re.sub(r"_\{[^}]*\}|\\mathrm\{[^}]*\}", "", den).strip()
        if re.fullmatch(r"\\?[a-z]", den_bare):
            return r"\frac{" + dotted(num) + "}{" + den + "}"
        return r"\frac{" + dotted(num) + "}{" + dotted(den) + "}"

    s = re.sub(r"\\dot\{\\frac\}\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}",
               _fix_dot_frac, s)
    for _ in range(6):
        merged = re.sub(r"\\mathrm\{([^{}]*)\}([./,-]?)\\mathrm\{",
                        lambda m: "\\mathrm{" + m.group(1) + m.group(2), s)
        if merged == s:
            break
        s = merged
    s = re.sub(r"\\sqrt\s*(\d+(?:\.\d+)?|\\?[A-Za-z]+(?:\^\{[^}]*\})?)", r"\\sqrt{\1}", s)
    s = re.sub(r"\s+([)\]}.,;])", r"\1", s)
    s = re.sub(r"([([{])\s+", r"\1", s)
    s = re.sub(r"\s*\^\{\s*\\circ\s*\}", "^{\\\\circ}", s)
    s = re.sub(r"(?<![{^])\\circ", "^{\\\\circ}", s)
    return s


# --------------------------------------------------------------------------
# line rendering: characters -> Markdown with embedded LaTeX
# --------------------------------------------------------------------------

DELIM_FONTS = {"txexs", "Symbol"}
FLAT_FONTS = DELIM_FONTS | MONO_FONTS


_script_levels = partial(pdf_equations.script_levels, flat_fonts=FLAT_FONTS)


def _is_mathchar(ch):
    if font_class(ch.font) == "math":
        return True
    cp = ord(ch.c[0])
    return 0x1D400 <= cp <= 0x1D7FF or (0xD400 <= cp <= 0xD7FF and font_class(ch.font) != "figure")


def _style_of(ch):
    bold = "Bold" in ch.font or ch.font.endswith("B") or "RB" in ch.font
    italic = "Ital" in ch.font or ch.font.endswith("I") or "Slanted" in ch.font
    return ("**" if bold and not italic else
            "***" if bold and italic else
            "*" if italic else "")


COMBINING_DOT = "\u0307"
COMBINING_DIAERESIS = "\u0308"


def _merge_combining_marks(atoms):
    """Turn a combining dot/delta prefix into ``\\dot{}`` / ``\\ddot{}`` on the base."""
    out = []
    k = 0
    while k < len(atoms):
        ch, path, _ = atoms[k]
        if ch.c in (COMBINING_DOT, COMBINING_DIAERESIS) and k + 1 < len(atoms):
            nxt, npath, _ = atoms[k + 1]
            if nxt.c.strip() and not npath:
                cmd = "\\ddot" if ch.c == COMBINING_DIAERESIS else "\\dot"
                base = char_to_latex(nxt.c) if len(nxt.c) == 1 else nxt.c
                merged = type(nxt)(f"{cmd}{{{base}}}", ch.x, nxt.y, nxt.size, nxt.font)
                out.append([merged, (), ""])
                k += 2
                continue
        out.append(atoms[k])
        k += 1
    return out


def _emit_math(atoms):
    out = []
    open_paths = []
    upright = []

    def flush_upright():
        if upright:
            word = "".join(upright)
            out.append("\\" + word + " " if word in MATH_WORDS
                       else "\\mathrm{" + word + "}")
            upright.clear()

    for ch, path, _ in atoms:
        path = list(path)
        if path != open_paths[:len(path)] or len(path) != len(open_paths):
            flush_upright()
        while len(open_paths) > len(path) or (open_paths and path[:len(open_paths)] != open_paths):
            out.append("}")
            open_paths.pop()
        while len(open_paths) < len(path):
            kind = path[len(open_paths)]
            out.append(kind + "{")
            open_paths.append(kind)
        c = ch.c
        if not c.strip():
            flush_upright()
            out.append(" ")
            continue
        if len(c) != 1:
            flush_upright()
            out.append(c)
            continue
        if c in ("\u00a4", COMBINING_DOT):
            flush_upright()
            out.append("\\dot{}")
            continue
        if c == COMBINING_DIAERESIS:
            flush_upright()
            out.append("\\ddot{}")
            continue
        if font_class(ch.font) == "text" and c.isalpha():
            upright.append(c)
            continue
        flush_upright()
        piece = char_to_latex(c)
        out.append(piece + " " if re.fullmatch(r"\\[a-zA-Z]+", piece) else piece)
    flush_upright()
    out.extend("}" * len(open_paths))
    return _tidy_math("".join(out))


_renderer = LineRenderer(
    font_class, _is_mathchar, _script_levels, _style_of, _emit_math,
    merge_marks=_merge_combining_marks,
)
render_line = _renderer.render_line
render_math_only = _renderer.render_math_only


def render_fraction_region(chars, bars):
    return pdf_equations.render_fraction_region(chars, bars, render_math_only, _tidy_math)
