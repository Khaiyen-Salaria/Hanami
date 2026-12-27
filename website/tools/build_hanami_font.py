"""Build original Hanami Flow display fonts from the authored outlines below.

No outlines are imported from another typeface. Requires fonttools, brotli,
and skia-pathops. Run from any directory with Python 3.10 or newer.
"""
from pathlib import Path
import unicodedata

import pathops
from fontTools import agl
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib.path import parse_path

DEST = Path(__file__).resolve().parent.parent / "assets/fonts"

# Original centerline drawings, in a 1,000-unit em. The modest oval proportions,
# open apertures, lifted a/u terminals, and soft shoulders define Hanami Flow.
# Each tuple is (advance width, SVG path in font coordinates).
DRAWINGS = {
    "A": (650, "M75 34L325 690L575 34 M170 270H480"),
    "B": (620, "M100 34V690H318C545 690 557 368 321 368H100 M320 368C578 368 578 34 325 34H100"),
    "C": (660, "M565 587C510 660 443 701 337 701C164 701 81 560 81 360C81 160 171 23 337 23C442 23 510 63 568 140"),
    "D": (675, "M100 34V690H310C505 690 585 543 585 360C585 175 503 34 310 34Z"),
    "E": (560, "M485 690H100V34H485 M100 370H433"),
    "F": (545, "M480 690H100V34 M100 378H425"),
    "G": (690, "M580 588C519 663 448 701 338 701C167 701 81 558 81 360C81 163 168 23 340 23C446 23 524 63 587 127V330H378"),
    "H": (680, "M100 34V690 M580 34V690 M100 367H580"),
    "I": (300, "M150 34V690 M87 690H213 M87 34H213"),
    "J": (500, "M400 690V210C400 86 337 23 235 23C144 23 88 72 64 148"),
    "K": (620, "M100 34V690 M536 690L100 273 M297 459L552 34"),
    "L": (525, "M100 690V34H455"),
    "M": (820, "M100 34V690L410 258L720 690V34"),
    "N": (695, "M100 34V690L595 34V690"),
    "O": (710, "M355 701C173 701 81 558 81 362C81 166 173 23 355 23C537 23 629 166 629 362C629 558 537 701 355 701Z"),
    "P": (595, "M100 34V690H312C565 690 565 333 312 333H100"),
    "Q": (710, "M355 701C173 701 81 558 81 362C81 166 173 23 355 23C537 23 629 166 629 362C629 558 537 701 355 701Z M418 182L630 -57"),
    "R": (630, "M100 34V690H321C562 690 565 348 321 348H100 M329 348L560 34"),
    "S": (610, "M514 594C462 664 393 701 300 701C170 701 92 631 92 535C92 322 524 425 524 205C524 96 440 23 303 23C205 23 126 62 76 132"),
    "T": (585, "M55 690H530 M292 690V34"),
    "U": (675, "M97 690V258C97 101 177 23 337 23C497 23 578 101 578 258V690"),
    "V": (635, "M70 690L317 34L565 690"),
    "W": (940, "M70 690L258 34L470 590L682 34L870 690"),
    "X": (620, "M80 690L540 34 M540 690L80 34"),
    "Y": (620, "M65 690L310 350L555 690 M310 350V34"),
    "Z": (600, "M90 690H510L85 34H520"),
    "a": (570, "M463 426C419 480 362 502 287 502C154 502 80 409 80 265C80 120 154 24 284 24C366 24 425 66 464 131 M464 490V111C464 53 484 34 510 34"),
    "b": (575, "M100 690V34 M101 407C144 470 204 502 285 502C420 502 495 406 495 265C495 121 420 24 285 24C207 24 146 60 101 123"),
    "c": (520, "M441 435C397 481 346 502 281 502C151 502 80 405 80 263C80 120 151 24 281 24C346 24 397 48 441 95"),
    "d": (575, "M475 690V34 M474 407C431 470 371 502 290 502C155 502 80 406 80 265C80 121 155 24 290 24C368 24 429 60 474 123"),
    "e": (545, "M85 277H465C465 420 407 502 282 502C152 502 80 402 80 263C80 121 160 24 294 24C365 24 417 50 461 93"),
    "f": (355, "M135 34V535C135 654 190 706 276 706C302 706 324 702 343 692 M65 490H306"),
    "g": (575, "M475 490V16C475 -131 399 -194 275 -194C200 -194 146 -174 107 -142 M474 409C431 471 371 502 290 502C155 502 80 406 80 265C80 121 155 24 290 24C368 24 429 60 474 123"),
    "h": (575, "M100 690V34 M100 343C139 449 210 502 296 502C411 502 475 425 475 300V34"),
    "i": (250, "M125 490V34 M125 680V679"),
    "j": (270, "M158 490V-81C158 -161 115 -194 47 -194 M158 680V679"),
    "k": (535, "M100 690V34 M449 490L100 190 M271 338L467 34"),
    "l": (275, "M111 690V110C111 55 135 29 186 34"),
    "m": (850, "M100 490V34 M100 354C135 451 189 502 263 502C368 502 415 427 415 310V34 M415 354C448 452 504 502 579 502C687 502 750 427 750 310V34"),
    "n": (575, "M100 490V34 M100 343C139 449 210 502 296 502C411 502 475 425 475 300V34"),
    "o": (575, "M287 502C151 502 80 405 80 263C80 121 151 24 287 24C423 24 495 121 495 263C495 405 423 502 287 502Z"),
    "p": (575, "M100 490V-184 M101 407C144 470 204 502 285 502C420 502 495 406 495 265C495 121 420 24 285 24C207 24 146 60 101 123"),
    "q": (575, "M475 490V-184 M474 407C431 470 371 502 290 502C155 502 80 406 80 265C80 121 155 24 290 24C368 24 429 60 474 123"),
    "r": (385, "M100 490V34 M100 335C131 437 195 502 271 502C292 502 316 496 339 483"),
    "s": (490, "M409 430C368 477 314 502 249 502C153 502 90 451 90 381C90 229 413 308 413 158C413 77 347 24 245 24C173 24 117 52 76 95"),
    "t": (365, "M142 635V161C142 67 188 24 262 24C288 24 309 29 327 39 M62 490H310"),
    "u": (575, "M100 490V222C100 96 164 24 278 24C363 24 435 77 474 182 M475 490V109C475 55 490 34 515 34"),
    "v": (520, "M70 490L260 34L450 490"),
    "w": (765, "M65 490L211 34L382 425L553 34L700 490"),
    "x": (510, "M80 490L430 34 M430 490L80 34"),
    "y": (525, "M73 490L269 34 M454 490L236 -49C204 -146 157 -194 87 -194"),
    "z": (495, "M83 490H413L80 34H420"),
    "0": (610, "M305 701C149 701 83 560 83 362C83 164 149 23 305 23C461 23 527 164 527 362C527 560 461 701 305 701Z"),
    "1": (420, "M75 556L235 690V34 M100 34H350"),
    "2": (575, "M83 539C95 642 175 701 285 701C402 701 485 636 485 529C485 420 412 360 310 273L82 72V34H500"),
    "3": (575, "M89 614C139 669 202 701 286 701C411 701 482 631 482 537C482 438 411 373 296 373H246 M296 373C423 373 497 306 497 200C497 93 412 23 283 23C191 23 124 58 76 117"),
    "4": (605, "M415 34V690L72 230H530"),
    "5": (575, "M478 690H130L108 382C150 410 204 425 270 425C401 425 495 347 495 224C495 107 409 23 280 23C193 23 128 53 79 107"),
    "6": (590, "M471 628C425 674 378 701 307 701C157 701 82 542 82 342C82 141 154 23 301 23C429 23 510 112 510 237C510 356 435 433 314 433C221 433 141 385 88 304"),
    "7": (555, "M75 690H486L204 34"),
    "8": (600, "M300 373C172 373 97 441 97 537C97 634 175 701 300 701C425 701 503 634 503 537C503 441 428 373 300 373C164 373 83 304 83 200C83 93 166 23 300 23C434 23 517 93 517 200C517 304 436 373 300 373Z"),
    "9": (590, "M119 97C165 50 212 23 283 23C433 23 508 183 508 383C508 583 436 701 289 701C161 701 80 612 80 487C80 368 155 291 276 291C369 291 449 339 502 420"),
    ".": (250, "M125 39V38"),
    ",": (250, "M147 50C147 -6 133 -48 100 -78"),
    ":": (250, "M125 397V396 M125 39V38"),
    ";": (250, "M125 397V396 M147 50C147 -6 133 -48 100 -78"),
    "!": (260, "M130 690V240 M130 39V38"),
    "?": (525, "M80 558C89 649 160 701 263 701C367 701 444 642 444 546C444 389 268 410 268 267V224 M268 39V38"),
    "-": (390, "M90 280H300"),
    "–": (560, "M65 280H495"),
    "—": (880, "M65 280H815"),
    "_": (540, "M65 -140H475"),
    "'": (230, "M115 690V535"),
    '"': (360, "M105 690V535 M255 690V535"),
    "‘": (240, "M155 708C110 659 97 613 97 563"),
    "’": (240, "M97 708C97 658 110 612 155 563"),
    "“": (390, "M155 708C110 659 97 613 97 563 M305 708C260 659 247 613 247 563"),
    "”": (390, "M97 708C97 658 110 612 155 563 M247 708C247 658 260 612 305 563"),
    "(": (340, "M254 756C148 664 93 509 93 340C93 171 148 16 254 -76"),
    ")": (340, "M86 756C192 664 247 509 247 340C247 171 192 16 86 -76"),
    "[": (340, "M260 745H110V-65H260"),
    "]": (340, "M80 745H230V-65H80"),
    "{": (380, "M295 745C184 745 170 692 170 583V467C170 388 133 352 75 340C133 328 170 292 170 213V97C170 -12 184 -65 295 -65"),
    "}": (380, "M85 745C196 745 210 692 210 583V467C210 388 247 352 305 340C247 328 210 292 210 213V97C210 -12 196 -65 85 -65"),
    "/": (435, "M70 -55L365 755"),
    "\\": (435, "M70 755L365 -55"),
    "|": (250, "M125 755V-80"),
    "+": (580, "M290 535V95 M70 315H510"),
    "=": (580, "M85 420H495 M85 210H495"),
    "<": (545, "M450 545L95 315L450 85"),
    ">": (545, "M95 545L450 315L95 85"),
    "*": (460, "M230 700V370 M73 586L387 484 M133 401L327 669 M73 484L387 586 M133 669L327 401"),
    "#": (660, "M270 690L160 34 M500 690L390 34 M95 455H585 M70 260H560"),
    "%": (780, "M100 34L680 690 M205 693C123 693 77 634 77 548C77 462 123 403 205 403C287 403 333 462 333 548C333 634 287 693 205 693Z M575 321C493 321 447 262 447 176C447 90 493 31 575 31C657 31 703 90 703 176C703 262 657 321 575 321Z"),
    "&": (690, "M573 371C545 152 445 23 289 23C158 23 78 97 78 199C78 306 183 360 283 430C362 484 413 526 413 594C413 659 366 701 296 701C217 701 165 650 165 581C165 480 283 352 604 34"),
    "@": (900, "M595 503V222C595 167 642 148 683 176C743 216 779 311 779 409C779 583 652 702 452 702C224 702 92 542 92 325C92 109 230 -16 448 -16C557 -16 651 13 725 56 M595 425C556 481 508 505 448 505C341 505 278 423 278 301C278 184 336 118 426 118C494 118 547 160 594 238"),
    "$": (610, "M514 594C462 664 393 701 300 701C170 701 92 631 92 535C92 322 524 425 524 205C524 96 440 23 303 23C205 23 126 62 76 132 M303 785V-62"),
    "€": (650, "M562 595C504 667 443 701 341 701C178 701 105 561 105 360C105 159 178 23 341 23C442 23 504 59 562 130 M65 440H433 M65 280H400"),
    "£": (575, "M480 614C438 672 386 701 319 701C210 701 152 629 152 523V205C152 113 118 63 76 34H500 M80 351H382"),
    "₱": (645, "M135 34V690H335C561 690 561 340 335 340H135 M65 560H575 M65 455H575"),
    "·": (250, "M125 282V281"),
    "•": (290, "M145 282V281"),
    "…": (700, "M115 39V38 M350 39V38 M585 39V38"),
    "~": (600, "M80 266C146 352 206 352 299 297C392 242 452 242 520 328"),
    "^": (460, "M80 493L230 690L380 493"),
    "`": (300, "M95 750L205 620"),
    "°": (365, "M182 702C119 702 78 660 78 598C78 536 119 494 182 494C245 494 287 536 287 598C287 660 245 702 182 702Z"),
}


def glyph_name(char):
    return agl.UV2AGL.get(ord(char), f"uni{ord(char):04X}")


def stroked(drawing, width):
    path = pathops.Path()
    parse_path(drawing, path.getPen())
    path.stroke(width, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 4)
    path.convertConicsToQuads(0.2)
    path.simplify()
    return path


def build(weight, stroke, style):
    glyphs = {}
    metrics = {}
    cmap = {}

    def add(char, advance, drawing, stroke_width=stroke):
        name = glyph_name(char)
        pen = TTGlyphPen(None)
        if drawing:
            outline = stroked(drawing, stroke_width)
            outline.draw(Cu2QuPen(pen, max_err=0.7, reverse_direction=True))
        glyph = pen.glyph()
        glyph.recalcBounds(None)
        glyphs[name] = glyph
        metrics[name] = (advance, getattr(glyph, 'xMin', 0))
        cmap[ord(char)] = name

    for char, (advance, drawing) in DRAWINGS.items():
        add(char, advance, drawing, stroke * (1.6 if char == '•' else 1))
    add(' ', 255, '')
    add('\u00a0', 255, '')

    # Original accent outlines, composed with our original base glyph drawings.
    accents = {
        '\u0301': 'M-65 624L65 752',
        '\u0300': 'M65 624L-65 752',
        '\u0302': 'M-100 630L0 738L100 630',
        '\u0303': 'M-115 666C-72 719 -31 719 12 681C55 643 96 643 133 696',
        '\u0308': 'M-90 679V678 M90 679V678',
        '\u030a': 'M0 747C-55 747 -87 714 -87 668C-87 622 -55 589 0 589C55 589 87 622 87 668C87 714 55 747 0 747Z',
        '\u0327': 'M15 0L-30 -74C70 -74 81 -170 -16 -187C-44 -192 -68 -185 -83 -179',
    }
    for code in range(0x00C0, 0x0180):
        char = chr(code)
        decomposed = unicodedata.normalize('NFD', char)
        if len(decomposed) != 2 or decomposed[0] not in DRAWINGS or decomposed[1] not in accents:
            continue
        base, accent = decomposed
        advance, drawing = DRAWINGS[base]
        if base == 'i':
            drawing = 'M125 490V34'
        combined = stroked(drawing, stroke)
        accent_path = stroked(accents[accent], stroke * .82)
        offset_y = 190 if base.isupper() and accent != '\u0327' else 0
        shifted = pathops.Path()
        accent_path.draw(TransformPen(shifted.getPen(), (1,0,0,1,advance/2,offset_y)))
        combined.addPath(shifted)
        combined.simplify()
        pen = TTGlyphPen(None)
        combined.draw(Cu2QuPen(pen,max_err=.7,reverse_direction=True))
        glyph = pen.glyph(); glyph.recalcBounds(None)
        name = glyph_name(char)
        glyphs[name] = glyph; metrics[name] = (advance, glyph.xMin); cmap[code] = name

    notdef = TTGlyphPen(None)
    stroked('M100 34V690H490V34Z M100 34L490 690',stroke).draw(Cu2QuPen(notdef,max_err=.7,reverse_direction=True))
    glyphs['.notdef'] = notdef.glyph(); metrics['.notdef'] = (590, 100-round(stroke/2))
    builder = FontBuilder(1000, isTTF=True)
    builder.setupGlyphOrder(['.notdef'] + list(glyphs.keys())[:-1])
    builder.setupCharacterMap(cmap)
    builder.setupGlyf(glyphs)
    builder.setupHorizontalMetrics(metrics)
    builder.setupHorizontalHeader(ascent=980, descent=-250, lineGap=0)
    builder.setupNameTable({
        'familyName': 'Hanami Flow',
        'styleName': style,
        'uniqueFontIdentifier': f'Hanami Flow {style} 1.000',
        'fullName': f'Hanami Flow {style}',
        'psName': f'HanamiFlow-{style}',
        'version': 'Version 1.000',
        'copyright': 'Copyright 2026 Khaiyen Salaria. Original typeface created for Hanami CRM.',
        'description': 'Original display typeface for Hanami. Clear letterforms, fluid shoulders, and softly lifted terminals.',
        'licenseDescription': 'Distributed under the MIT License. See Hanami-Flow-LICENSE.txt.',
    })
    builder.setupOS2(version=4, sTypoAscender=980, sTypoDescender=-250, sTypoLineGap=0,
                     usWinAscent=1000, usWinDescent=250, usWeightClass=weight,
                     sxHeight=520, sCapHeight=720, fsType=0,
                     fsSelection=(1 << 6 if weight == 400 else 0) | (1 << 7))
    builder.setupPost()
    builder.setupMaxp()
    # Explicit optical pairs; no outlines or spacing data copied from other fonts.
    pairs = {
        'AV':-55,'AW':-38,'AY':-52,'AT':-35,'VA':-55,'WA':-38,'YA':-52,
        'Ta':-45,'Te':-45,'To':-45,'Tr':-32,'Tu':-35,'Ty':-28,
        'Va':-36,'Ve':-36,'Vo':-36,'Wa':-24,'We':-24,'Wo':-24,
        'Ya':-48,'Ye':-48,'Yo':-48,'Yu':-38,'LT':-32,'LV':-25,'LY':-38,
        'FA':-27,'Pa':-18,'Po':-18,'fi':-12,'fl':-12,'ro':-12,'ra':-8,
        'rt':-12,'ry':-10,'ve':-9,'vo':-9,'we':-8,'wo':-8,'yo':-9,
    }
    rules='\n'.join(f'pos {glyph_name(a)} {glyph_name(b)} {value};' for (a,b),value in pairs.items())
    addOpenTypeFeaturesFromString(builder.font, 'languagesystem DFLT dflt; languagesystem latn dflt; feature kern {\n'+rules+'\n} kern;')
    builder.font['head'].created = builder.font['head'].modified = 3881001600
    basename = f'hanami-flow-{style.lower()}'
    builder.save(DEST / f'{basename}.ttf')
    builder.font.flavor = 'woff2'
    builder.font.save(DEST / f'{basename}.woff2')
    print(f'{basename}: {len(cmap)} supported characters; TTF and WOFF2 written.')


if __name__ == '__main__':
    DEST.mkdir(exist_ok=True, parents=True)
    build(400, 64, 'Regular')
    build(500, 78, 'Medium')
