#!/usr/bin/env python3
"""
Agenda Scolaire 2026–2027 - Production-Ready PDF Generator for Amazon KDP

This module generates a professional printable PDF agenda with a football theme,
optimized for Amazon KDP paperback interior specifications.

Author: Senior Python Developer
Version: 1.0.0
"""

from datetime import date, timedelta
import math
from reportlab.pdfgen import canvas
from reportlab.lib.colors import black, white, gray, darkgray, green
COLOR_LIGHT_GRAY = gray


# =============================================================================
# CONSTANTS - AMAZON KDP SPECIFICATIONS
# =============================================================================

TRIM_WIDTH_CM = 15.24
TRIM_HEIGHT_CM = 22.86
BLEED_CM = 0.32
PAGE_WIDTH_CM = TRIM_WIDTH_CM + 2 * BLEED_CM
PAGE_HEIGHT_CM = TRIM_HEIGHT_CM + 2 * BLEED_CM
MARGIN_INSIDE_CM = 1.27
MARGIN_OUTSIDE_CM = 0.95
MARGIN_TOP_CM = 0.95
MARGIN_BOTTOM_CM = 0.95
CM_TO_POINT = 28.346
PAGE_WIDTH = PAGE_WIDTH_CM * CM_TO_POINT
PAGE_HEIGHT = PAGE_HEIGHT_CM * CM_TO_POINT
SAFE_LEFT = MARGIN_INSIDE_CM * CM_TO_POINT
SAFE_RIGHT = PAGE_WIDTH - (MARGIN_OUTSIDE_CM * CM_TO_POINT)
SAFE_TOP = PAGE_HEIGHT - (MARGIN_TOP_CM * CM_TO_POINT)
SAFE_BOTTOM = MARGIN_BOTTOM_CM * CM_TO_POINT
CONTENT_WIDTH = SAFE_RIGHT - SAFE_LEFT

FONT_REGULAR = "Helvetica"
FONT_BOLD = "Helvetica-Bold"
FONT_OBLIQUE = "Helvetica-Oblique"
TITLE_SIZE = 24
SUBTITLE_SIZE = 18
SECTION_HEADER_SIZE = 14
BODY_SIZE = 11
SMALL_SIZE = 9
CAPTION_SIZE = 8

COLOR_BLACK = black
COLOR_DARK_GRAY = darkgray
COLOR_MEDIUM_GRAY = gray
COLOR_FOOTBALL_TEXT = black  # Pure black for crisp print legibility

START_DATE = date(2026, 9, 1)
END_DATE = date(2027, 6, 30)

JOURS_SEMAINE = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]
MOIS_NOMS = ["", "Janvier", "Fevrier", "Mars", "Avril", "Mai", "Juin",
             "Juillet", "Aout", "Septembre", "Octobre", "Novembre", "Decembre"]

FOOTBALL_QUOTES = [
    "Le succes n'est pas un accident, c'est un travail acharne.",
    "Croyez en vos reves et ils se realiseront.",
    "Chaque match est une nouvelle opportunite.",
    "L'echec n'existe pas, seulement l'apprentissage.",
    "Donnez le meilleur de vous-meme a chaque instant.",
    "La victoire appartient a ceux qui y croient.",
    "Un but a la fois, construisez votre succes.",
    "La perseverance est la cle de la reussite.",
    "Jouez avec passion, gagnez avec humilite.",
    "Chaque defi est une chance de grandir.",
]

VACANCES_SCOLAIRES = [
    ("Toussaint", "24 octobre 2026", "9 novembre 2026"),
    ("Noel", "19 decembre 2026", "4 janvier 2027"),
    ("Hiver", "13 fevrier 2027", "1 mars 2027"),
    ("Printemps", "10 avril 2027", "26 avril 2027"),
    ("Ete", "1 juillet 2027", "Rentree septembre"),
]


def format_date_french(d):
    jour = JOURS_SEMAINE[d.weekday()]
    mois = MOIS_NOMS[d.month]
    return f"{jour} {d.day} {mois} {d.year}"


def get_football_quote(index):
    return FOOTBALL_QUOTES[index % len(FOOTBALL_QUOTES)]


def draw_football_icon(c, x, y, size=20):
    radius = size / 2
    c.setStrokeColor(COLOR_DARK_GRAY)
    c.setLineWidth(1.5)
    c.circle(x, y, radius, stroke=1, fill=0)
    c.setLineWidth(1)
    pentagon_radius = radius * 0.4
    for i in range(5):
        angle1 = (72 * i - 18) * math.pi / 180
        angle2 = (72 * i + 54) * math.pi / 180
        x1 = x + pentagon_radius * 0.9 * math.cos(angle1)
        y1 = y + pentagon_radius * 0.9 * math.sin(angle1)
        x2 = x + pentagon_radius * 0.9 * math.cos(angle2)
        y2 = y + pentagon_radius * 0.9 * math.sin(angle2)
        c.line(x1, y1, x2, y2)
    for i in range(5):
        angle = (72 * i) * math.pi / 180
        px = x + radius * 0.7 * math.cos(angle)
        py = y + radius * 0.7 * math.sin(angle)
        c.circle(px, py, radius * 0.15, stroke=1, fill=0)


def draw_goal_icon(c, x, y, size=25):
    c.setStrokeColor(COLOR_DARK_GRAY)
    c.setLineWidth(1.5)
    post_height = size * 0.6
    post_width = size * 0.8
    c.line(x - post_width/2, y, x - post_width/2, y + post_height)
    c.line(x + post_width/2, y, x + post_width/2, y + post_height)
    c.line(x - post_width/2, y + post_height, x + post_width/2, y + post_height)
    c.setLineWidth(0.5)
    for i in range(3):
        offset = (i - 1) * post_width / 4
        c.line(x + offset, y + post_height, x + offset * 0.7, y)


def draw_whistle_icon(c, x, y, size=20):
    c.setStrokeColor(COLOR_DARK_GRAY)
    c.setLineWidth(1.5)
    c.ellipse(x - size*0.3, y - size*0.15, x + size*0.2, y + size*0.25, stroke=1, fill=0)
    c.line(x + size*0.2, y, x + size*0.4, y)
    c.circle(x - size*0.35, y + size*0.1, size*0.08, stroke=1, fill=0)


def draw_trophy_icon(c, x, y, size=25):
    c.setStrokeColor(COLOR_DARK_GRAY)
    c.setLineWidth(1.5)
    cup_width = size * 0.5
    cup_height = size * 0.4
    # Draw cup as semi-circle arc
    c.arc(x - cup_width/2, y, x + cup_width/2, y + cup_height, 0, 180)
    c.line(x - cup_width/2, y, x - cup_width/2, y - cup_height/2)
    c.line(x + cup_width/2, y, x + cup_width/2, y - cup_height/2)
    c.line(x - cup_width/3, y - cup_height/2, x + cup_width/3, y - cup_height/2)
    c.line(x - cup_width/4, y - cup_height/2 - size*0.1, 
           x + cup_width/4, y - cup_height/2 - size*0.1)


def draw_star_icon(c, x, y, size=12):
    c.setStrokeColor(COLOR_DARK_GRAY)
    c.setLineWidth(1)
    outer_r = size / 2
    inner_r = outer_r * 0.4
    path = c.beginPath()
    for i in range(10):
        angle = (i * 36 - 90) * math.pi / 180
        r = outer_r if i % 2 == 0 else inner_r
        px = x + r * math.cos(angle)
        py = y + r * math.sin(angle)
        if i == 0:
            path.moveTo(px, py)
        else:
            path.lineTo(px, py)
    path.close()
    c.drawPath(path, stroke=1, fill=0)


def draw_corner_flag_icon(c, x, y, size=20):
    c.setStrokeColor(COLOR_DARK_GRAY)
    c.setLineWidth(1.5)
    c.line(x, y, x, y + size)
    flag_path = c.beginPath()
    flag_path.moveTo(x, y + size)
    flag_path.lineTo(x + size * 0.6, y + size * 0.7)
    flag_path.lineTo(x, y + size * 0.4)
    flag_path.close()
    c.drawPath(flag_path, stroke=1, fill=0)


def draw_field_lines(c, x, y, width, height):
    c.setStrokeColor(COLOR_LIGHT_GRAY)
    c.setLineWidth(0.5)
    for i in range(5):
        line_y = y + (height / 5) * i
        c.line(x, line_y, x + width, line_y)
    for i in range(4):
        line_x = x + (width / 4) * i
        c.line(line_x, y, line_x, y + height)


def draw_soccer_ball_pattern(c, x, y, radius=100):
    c.setStrokeColor(COLOR_LIGHT_GRAY)
    c.setLineWidth(0.5)
    for i in range(4):
        r = radius * (i + 1) / 5
        c.circle(x, y, r, stroke=1, fill=0)
    for i in range(12):
        angle = i * 30 * math.pi / 180
        end_x = x + radius * math.cos(angle)
        end_y = y + radius * math.sin(angle)
        c.line(x, y, end_x, end_y)


def draw_footer(c, page_number, is_inside=True):
    """
    Draw the footer with page number and decorative star.
    
    Args:
        c: canvas object
        page_number: current page number to display
        is_inside: True if this is an inside (even) page
    """
    # Raise footer slightly away from trim/bleed margin for safe printing
    footer_y = MARGIN_BOTTOM_CM * CM_TO_POINT / 2 + 5  # Add 5pt vertical padding
    pn_x = SAFE_RIGHT - 30 if is_inside else SAFE_LEFT + 30
    c.setFont(FONT_REGULAR, SMALL_SIZE)
    c.setFillColor(COLOR_DARK_GRAY)
    c.drawString(pn_x, footer_y, str(page_number))
    draw_star_icon(c, pn_x - 20 if is_inside else pn_x + 40, footer_y + 2, 8)


def draw_section_box(c, x, y, width, height, title, lined=True, num_lines=5, 
                     title_color=None, line_color=None):
    """
    Draw a section box with optional lined area.
    
    Args:
        c: canvas object
        x, y: bottom-left coordinates
        width, height: box dimensions
        title: section title text
        lined: whether to draw horizontal lines inside
        num_lines: number of horizontal lines to draw
        title_color: color for the title (default: COLOR_FOOTBALL_TEXT)
        line_color: color for separator lines (default: COLOR_DARK_GRAY)
    """
    # Use pure black or very dark gray for crisp print legibility
    if title_color is None:
        title_color = COLOR_FOOTBALL_TEXT
    if line_color is None:
        line_color = COLOR_DARK_GRAY
    
    # Box border - use dark gray for visibility
    c.setStrokeColor(COLOR_DARK_GRAY)
    c.setLineWidth(0.5)
    c.rect(x, y, width, height, stroke=1, fill=0)
    
    # Title with padding - use pure black for crisp printing
    c.setFillColor(title_color)
    c.setFont(FONT_BOLD, BODY_SIZE)
    # Add horizontal padding (left: 8pt, right: 8pt) and vertical padding
    title_y = y + height - 20  # Vertical padding from top
    c.drawString(x + 8, title_y, title)
    
    # Separator line under title - use darker color
    c.setStrokeColor(line_color)
    c.setLineWidth(0.75)
    c.line(x + 6, y + height - 24, x + width - 6, y + height - 24)
    
    if lined:
        c.setLineWidth(0.25)
        c.setStrokeColor(COLOR_LIGHT_GRAY)
        # Adjust line area with proper padding
        line_area_height = height - 30  # Space for title and padding
        line_spacing = line_area_height / num_lines
        for i in range(1, num_lines + 1):
            line_y = y + 8 + (i - 1) * line_spacing
            c.line(x + 8, line_y, x + width - 8, line_y)


def draw_header_band(c, page_number):
    c.setFillColor(COLOR_LIGHT_GRAY)
    c.rect(SAFE_LEFT, SAFE_TOP - 25, CONTENT_WIDTH, 25, fill=1, stroke=0)
    icon_positions = [(SAFE_LEFT + 15, SAFE_TOP - 12),
                      (SAFE_LEFT + CONTENT_WIDTH / 2, SAFE_TOP - 12),
                      (SAFE_RIGHT - 15, SAFE_TOP - 12)]
    icons = [draw_corner_flag_icon, draw_football_icon, draw_corner_flag_icon]
    for pos, icon_func in zip(icon_positions, icons):
        icon_func(c, pos[0], pos[1], 15)


def create_document(filename):
    c = canvas.Canvas(filename, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    c.setTitle("Agenda Scolaire 2026-2027")
    c.setAuthor("Agenda Football Themed")
    return c


def draw_title_page(c):
    page_center_x = PAGE_WIDTH / 2
    draw_soccer_ball_pattern(c, page_center_x, PAGE_HEIGHT / 2, 200)
    title_y = PAGE_HEIGHT - 8 * CM_TO_POINT
    draw_football_icon(c, page_center_x, title_y + 20, 60)
    c.setFont(FONT_BOLD, TITLE_SIZE)
    c.setFillColor(COLOR_BLACK)
    c.drawCentredString(page_center_x, title_y, "AGENDA")
    c.setFont(FONT_BOLD, SUBTITLE_SIZE)
    c.drawCentredString(page_center_x, title_y - 30, "SCOLAIRE")
    c.setFont(FONT_BOLD, 36)
    c.setFillColor(COLOR_DARK_GRAY)
    c.drawCentredString(page_center_x, title_y - 70, "2026")
    c.drawCentredString(page_center_x, title_y - 100, "2027")
    c.setFont(FONT_OBLIQUE, BODY_SIZE)
    c.setFillColor(COLOR_MEDIUM_GRAY)
    c.drawCentredString(page_center_x, title_y - 140, "Edition Speciale Football")
    draw_goal_icon(c, page_center_x - 60, title_y - 180, 30)
    draw_trophy_icon(c, page_center_x + 60, title_y - 180, 30)
    bottom_y = 6 * CM_TO_POINT
    draw_field_lines(c, SAFE_LEFT, bottom_y, CONTENT_WIDTH, 50)
    c.setFont(FONT_REGULAR, SMALL_SIZE)
    c.setFillColor(COLOR_DARK_GRAY)
    c.drawCentredString(page_center_x, bottom_y - 20, "Planning & Organisation")
    c.showPage()
    return 2


def draw_profile_page(c):
    c.setFont(FONT_BOLD, SECTION_HEADER_SIZE)
    c.setFillColor(COLOR_BLACK)
    c.drawString(SAFE_LEFT, SAFE_TOP - 20, "INFORMATIONS PERSONNELLES")
    c.setStrokeColor(COLOR_DARK_GRAY)
    c.setLineWidth(2)
    c.line(SAFE_LEFT, SAFE_TOP - 28, SAFE_RIGHT, SAFE_TOP - 28)
    draw_football_icon(c, SAFE_RIGHT - 30, SAFE_TOP - 35, 25)
    fields = [("Nom :", 10), ("Prenom :", 10), ("Classe :", 10),
              ("Etablissement :", 10), ("Telephone :", 10), ("Email :", 10),
              ("Personne à contacter :", 10)]
    start_y = SAFE_TOP - 60
    for i, (label, _) in enumerate(fields):
        field_y = start_y - i * 45
        c.setFont(FONT_BOLD, BODY_SIZE)
        c.setFillColor(COLOR_DARK_GRAY)
        c.drawString(SAFE_LEFT, field_y, label)
        c.setStrokeColor(COLOR_LIGHT_GRAY)
        c.setLineWidth(0.5)
        box_width = CONTENT_WIDTH - 80
        c.rect(SAFE_LEFT, field_y - 25, box_width, 30, stroke=1, fill=0)
        c.setLineWidth(0.25)
        c.line(SAFE_LEFT + 5, field_y - 12, SAFE_LEFT + box_width - 5, field_y - 12)
    emergency_y = start_y - len(fields) * 45 - 30
    c.setFont(FONT_BOLD, BODY_SIZE)
    c.setFillColor(COLOR_BLACK)
    c.drawString(SAFE_LEFT, emergency_y, "En cas d'urgence :")
    c.setStrokeColor(COLOR_DARK_GRAY)
    c.setLineWidth(1)
    c.line(SAFE_LEFT, emergency_y - 5, SAFE_RIGHT, emergency_y - 5)
    notes_y = emergency_y - 40
    draw_section_box(c, SAFE_LEFT, notes_y - 100, CONTENT_WIDTH, 100,
                     "Notes supplementaires", lined=True, num_lines=4)
    draw_whistle_icon(c, SAFE_LEFT + 30, notes_y - 120, 20)
    draw_star_icon(c, SAFE_RIGHT - 30, notes_y - 115, 15)
    draw_footer(c, 2, is_inside=False)
    c.showPage()
    return 3


def draw_calendar_year(c, year, start_y):
    c.setFont(FONT_BOLD, SUBTITLE_SIZE)
    c.setFillColor(COLOR_BLACK)
    c.drawCentredString(PAGE_WIDTH / 2, start_y, str(year))
    months_per_row = 3
    month_width = CONTENT_WIDTH / months_per_row - 10
    months = range(9, 13) if year == 2026 else range(1, 7)
    current_y = start_y - 35
    row = col = 0
    for month in months:
        month_x = SAFE_LEFT + col * (month_width + 10)
        c.setFont(FONT_BOLD, BODY_SIZE)
        c.setFillColor(COLOR_DARK_GRAY)
        c.drawCentredString(month_x + month_width / 2, current_y, MOIS_NOMS[month])
        c.setFont(FONT_REGULAR, SMALL_SIZE)
        days_short = ['L', 'M', 'M', 'J', 'V', 'S', 'D']
        for d, day in enumerate(days_short):
            c.drawCentredString(month_x + d * (month_width / 7), current_y - 15, day)
        first_day = date(year, month, 1)
        last_day = 31
        if month in [4, 6, 9, 11]:
            last_day = 30
        elif month == 2:
            last_day = 28
        start_weekday = first_day.weekday()
        c.setFont(FONT_REGULAR, CAPTION_SIZE)
        day_num = 1
        for week in range(6):
            for day_idx in range(7):
                if week == 0 and day_idx < start_weekday:
                    continue
                if day_num > last_day:
                    break
                day_x = month_x + day_idx * (month_width / 7)
                day_y = current_y - 30 - week * 15
                if day_idx >= 5:
                    c.setFillColor(COLOR_LIGHT_GRAY)
                    c.rect(day_x - 5, day_y - 10, 12, 12, fill=1, stroke=0)
                    c.setFillColor(COLOR_DARK_GRAY)
                c.drawCentredString(day_x, day_y - 3, str(day_num))
                day_num += 1
        col += 1
        if col >= months_per_row:
            col = 0
            row += 1
            if row >= 2:
                current_y -= 140
                row = 0
    return current_y - 150


def draw_calendars(c):
    page_number = 3
    c.setFont(FONT_BOLD, SECTION_HEADER_SIZE)
    c.setFillColor(COLOR_BLACK)
    c.drawCentredString(PAGE_WIDTH / 2, SAFE_TOP - 20, "CALENDRIER ANNUEL")
    c.setStrokeColor(COLOR_DARK_GRAY)
    c.setLineWidth(2)
    c.line(SAFE_LEFT, SAFE_TOP - 28, SAFE_RIGHT, SAFE_TOP - 28)
    y_2026 = SAFE_TOP - 50
    y_after_2026 = draw_calendar_year(c, 2026, y_2026)
    draw_footer(c, page_number, is_inside=False)
    c.showPage()
    if y_after_2026 <= SAFE_BOTTOM + 150:
        page_number += 1
        c.setFont(FONT_BOLD, SECTION_HEADER_SIZE)
        c.setFillColor(COLOR_BLACK)
        c.drawCentredString(PAGE_WIDTH / 2, SAFE_TOP - 20, "CALENDRIER 2027")
        c.setStrokeColor(COLOR_DARK_GRAY)
        c.setLineWidth(2)
        c.line(SAFE_LEFT, SAFE_TOP - 28, SAFE_RIGHT, SAFE_TOP - 28)
        draw_calendar_year(c, 2027, SAFE_TOP - 50)
        draw_footer(c, page_number, is_inside=True)
        c.showPage()
        page_number += 1
    return page_number


def draw_holidays_page(c):
    page_number = 5
    c.setFont(FONT_BOLD, SECTION_HEADER_SIZE)
    c.setFillColor(COLOR_BLACK)
    c.drawCentredString(PAGE_WIDTH / 2, SAFE_TOP - 20, "VACANCES SCOLAIRES")
    c.setStrokeColor(COLOR_DARK_GRAY)
    c.setLineWidth(2)
    c.line(SAFE_LEFT, SAFE_TOP - 28, SAFE_RIGHT, SAFE_TOP - 28)
    draw_trophy_icon(c, SAFE_RIGHT - 40, SAFE_TOP - 35, 30)
    header_y = SAFE_TOP - 60
    c.setFont(FONT_BOLD, BODY_SIZE)
    c.setFillColor(COLOR_DARK_GRAY)
    c.drawString(SAFE_LEFT, header_y, "Periode")
    c.drawString(SAFE_LEFT + CONTENT_WIDTH / 2, header_y, "Dates")
    c.setStrokeColor(COLOR_DARK_GRAY)
    c.setLineWidth(1)
    c.line(SAFE_LEFT, header_y - 8, SAFE_RIGHT, header_y - 8)
    current_y = header_y - 30
    for holiday_name, start_date, end_date in VACANCES_SCOLAIRES:
        c.setFont(FONT_REGULAR, BODY_SIZE)
        c.setFillColor(COLOR_BLACK)
        c.drawString(SAFE_LEFT, current_y, holiday_name)
        c.setFont(FONT_OBLIQUE, BODY_SIZE)
        c.setFillColor(COLOR_DARK_GRAY)
        c.drawString(SAFE_LEFT + CONTENT_WIDTH / 2, current_y, f"Du {start_date}")
        current_y -= 15
        c.setFont(FONT_REGULAR, SMALL_SIZE)
        c.drawString(SAFE_LEFT + CONTENT_WIDTH / 2, current_y, f"Au {end_date}")
        c.setStrokeColor(COLOR_LIGHT_GRAY)
        c.setLineWidth(0.5)
        c.line(SAFE_LEFT, current_y - 20, SAFE_RIGHT, current_y - 20)
        current_y -= 35
    note_y = current_y - 20
    c.setFont(FONT_OBLIQUE, SMALL_SIZE)
    c.setFillColor(COLOR_MEDIUM_GRAY)
    c.drawString(SAFE_LEFT, note_y, "Note: Les dates peuvent varier selon les zones.")
    draw_corner_flag_icon(c, SAFE_LEFT + 20, note_y - 30, 20)
    draw_footer(c, page_number, is_inside=False)
    c.showPage()
    return page_number + 1


def draw_timetable_page(c, semester, page_number):
    c.setFont(FONT_BOLD, SECTION_HEADER_SIZE)
    c.setFillColor(COLOR_BLACK)
    c.drawCentredString(PAGE_WIDTH / 2, SAFE_TOP - 20, f"EMPLOI DU TEMPS - SEMESTRE {semester}")
    c.setStrokeColor(COLOR_DARK_GRAY)
    c.setLineWidth(2)
    c.line(SAFE_LEFT, SAFE_TOP - 28, SAFE_RIGHT, SAFE_TOP - 28)
    if semester == 1:
        draw_football_icon(c, SAFE_RIGHT - 35, SAFE_TOP - 35, 25)
    else:
        draw_goal_icon(c, SAFE_RIGHT - 35, SAFE_TOP - 35, 25)
    days = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi"]
    hours = ["8h-9h", "9h-10h", "10h-11h", "11h-12h", "13h-14h",
             "14h-15h", "15h-16h", "16h-17h"]
    grid_start_y = SAFE_TOP - 60
    c.setFont(FONT_BOLD, SMALL_SIZE)
    c.setFillColor(COLOR_DARK_GRAY)
    c.drawString(SAFE_LEFT, grid_start_y, "Heure")
    for i, day in enumerate(days):
        col_x = SAFE_LEFT + 50 + i * ((CONTENT_WIDTH - 60) / 6)
        c.drawCentredString(col_x, grid_start_y, day)
    c.setStrokeColor(COLOR_LIGHT_GRAY)
    c.setLineWidth(0.5)
    c.line(SAFE_LEFT, grid_start_y - 10, SAFE_RIGHT, grid_start_y - 10)
    current_y = grid_start_y - 25
    row_height = 22
    for hour in hours:
        c.setFont(FONT_REGULAR, CAPTION_SIZE)
        c.setFillColor(COLOR_DARK_GRAY)
        c.drawString(SAFE_LEFT, current_y - 5, hour)
        c.setStrokeColor(COLOR_LIGHT_GRAY)
        c.line(SAFE_LEFT + 45, current_y - 10, SAFE_RIGHT, current_y - 10)
        for j in range(6):
            col_x = SAFE_LEFT + 50 + j * ((CONTENT_WIDTH - 60) / 6)
            c.line(col_x, current_y - 15, col_x, grid_start_y - 10)
        current_y -= row_height
    c.line(SAFE_RIGHT, current_y - 10, SAFE_RIGHT, grid_start_y - 10)
    notes_y = current_y - 30
    c.setFont(FONT_BOLD, BODY_SIZE)
    c.setFillColor(COLOR_BLACK)
    c.drawString(SAFE_LEFT, notes_y, "Notes:")
    c.setStrokeColor(COLOR_LIGHT_GRAY)
    c.setLineWidth(0.5)
    for i in range(4):
        c.line(SAFE_LEFT, notes_y - 10 - i * 20, SAFE_RIGHT, notes_y - 10 - i * 20)
    draw_footer(c, page_number, is_inside=(page_number % 2 == 0))
    c.showPage()
    return page_number + 1


def draw_contacts_page(c, page_number):
    c.setFont(FONT_BOLD, SECTION_HEADER_SIZE)
    c.setFillColor(COLOR_BLACK)
    c.drawCentredString(PAGE_WIDTH / 2, SAFE_TOP - 20, "CONTACTS IMPORTANTS")
    c.setStrokeColor(COLOR_DARK_GRAY)
    c.setLineWidth(2)
    c.line(SAFE_LEFT, SAFE_TOP - 28, SAFE_RIGHT, SAFE_TOP - 28)
    draw_whistle_icon(c, SAFE_RIGHT - 35, SAFE_TOP - 35, 25)
    contacts = [("Professeur principal", ""), ("Secretariat scolaire", ""),
                ("Infirmiere", ""), ("CPE / Vie scolaire", ""),
                ("Professeur de Mathematiques", ""), ("Professeur de Francais", ""),
                ("Professeur d'Histoire-Geo", ""), ("Professeur de Sciences", ""),
                ("Professeur d'Anglais", ""), ("Professeur d'EPS", "")]
    current_y = SAFE_TOP - 60
    for contact_name, _ in contacts:
        c.setFont(FONT_BOLD, BODY_SIZE)
        c.setFillColor(COLOR_DARK_GRAY)
        c.drawString(SAFE_LEFT, current_y, contact_name)
        c.setStrokeColor(COLOR_LIGHT_GRAY)
        c.setLineWidth(0.5)
        c.rect(SAFE_LEFT, current_y - 20, CONTENT_WIDTH, 25, stroke=1, fill=0)
        c.setLineWidth(0.25)
        c.line(SAFE_LEFT + 5, current_y - 8, SAFE_RIGHT - 5, current_y - 8)
        current_y -= 40
    draw_section_box(c, SAFE_LEFT, current_y - 10, CONTENT_WIDTH, 80,
                     "Autres contacts", lined=True, num_lines=3)
    draw_footer(c, page_number, is_inside=False)
    c.showPage()
    return page_number + 1


def draw_goals_page(c, page_number):
    c.setFont(FONT_BOLD, SECTION_HEADER_SIZE)
    c.setFillColor(COLOR_BLACK)
    c.drawCentredString(PAGE_WIDTH / 2, SAFE_TOP - 20, "OBJECTIFS DE L'ANNEE SCOLAIRE")
    c.setStrokeColor(COLOR_DARK_GRAY)
    c.setLineWidth(2)
    c.line(SAFE_LEFT, SAFE_TOP - 28, SAFE_RIGHT, SAFE_TOP - 28)
    draw_trophy_icon(c, SAFE_RIGHT - 35, SAFE_TOP - 35, 30)
    c.setFont(FONT_OBLIQUE, BODY_SIZE)
    c.setFillColor(COLOR_MEDIUM_GRAY)
    quote = "La victoire appartient a ceux qui y croient."
    c.drawCentredString(PAGE_WIDTH / 2, SAFE_TOP - 55, f'"{quote}"')
    current_y = SAFE_TOP - 85
    categories = [("Objectifs Academiques", 5), ("Objectifs Sportifs / Personnels", 4),
                  ("Projets Speciaux", 4), ("Habitudes a Developper", 4)]
    for category, num_lines in categories:
        c.setFont(FONT_BOLD, BODY_SIZE)
        c.setFillColor(COLOR_DARK_GRAY)
        c.drawString(SAFE_LEFT, current_y, category)
        c.setStrokeColor(COLOR_LIGHT_GRAY)
        c.setLineWidth(0.5)
        box_height = num_lines * 25 + 10
        c.rect(SAFE_LEFT, current_y - box_height, CONTENT_WIDTH, box_height,
               stroke=1, fill=0)
        c.setLineWidth(0.25)
        for i in range(num_lines):
            line_y = current_y - 25 - i * 25
            c.line(SAFE_LEFT + 5, line_y, SAFE_RIGHT - 5, line_y)
        current_y -= box_height + 25
    draw_star_icon(c, SAFE_LEFT + 20, current_y - 20, 15)
    draw_star_icon(c, SAFE_LEFT + 50, current_y - 30, 12)
    draw_star_icon(c, SAFE_LEFT + 80, current_y - 15, 18)
    draw_footer(c, page_number, is_inside=True)
    c.showPage()
    return page_number + 1


def draw_daily_page(c, current_date, page_number, day_index):
    """
    Draw a single daily planner page with football theme.
    
    Args:
        c: canvas object
        current_date: date object for the current day
        page_number: current page number
        day_index: index for rotating icons/quotes
    """
    is_inside = (page_number % 2 == 0)
    draw_header_band(c, page_number)
    formatted_date = format_date_french(current_date)
    c.setFont(FONT_BOLD, TITLE_SIZE)
    c.setFillColor(COLOR_BLACK)
    c.drawString(SAFE_LEFT, SAFE_TOP - 55, formatted_date)
    icon_funcs = [draw_football_icon, draw_goal_icon, draw_whistle_icon,
                  draw_trophy_icon, draw_corner_flag_icon]
    icon_func = icon_funcs[day_index % len(icon_funcs)]
    icon_func(c, SAFE_RIGHT - 30, SAFE_TOP - 65, 25)
    football_titles = ["Pret pour le coup d'envoi !", "En avant vers la victoire !",
                       "Mi-temps de la semaine !", "Continuez a jouer !",
                       "Objectif vendredi !", "Match du weekend !", "Repos du champion !"]
    title_index = current_date.weekday()
    c.setFont(FONT_OBLIQUE, BODY_SIZE)
    c.setFillColor(COLOR_DARK_GRAY)
    c.drawString(SAFE_LEFT, SAFE_TOP - 78, football_titles[title_index])
    
    content_start_y = SAFE_TOP - 100
    section_height = 70
    
    # DEVOIRS & LEÇONS section - Fixed spelling with cedilla Ç
    # Increased height and added proper padding to prevent text clipping
    draw_section_box(c, SAFE_LEFT, content_start_y - section_height,
                     CONTENT_WIDTH, section_height, "DEVOIRS & LEÇONS",
                     lined=True, num_lines=4)
    
    priority_y = content_start_y - section_height - 15
    draw_section_box(c, SAFE_LEFT, priority_y - 50, CONTENT_WIDTH / 2 - 5, 50,
                     "PRIORITES", lined=True, num_lines=2)
    objectives_y = priority_y
    draw_section_box(c, SAFE_LEFT + CONTENT_WIDTH / 2 + 5, objectives_y - 50,
                     CONTENT_WIDTH / 2 - 5, 50, "OBJECTIFS", lined=True, num_lines=2)
    
    # SCORE DU JOUR section - Adjusted dimensions to prevent "JOUR" overlapping top border
    score_y = priority_y - 65
    score_box_height = 42  # Increased height for better vertical spacing
    c.setFont(FONT_BOLD, BODY_SIZE)
    c.setFillColor(COLOR_FOOTBALL_TEXT)  # Pure black for crisp printing
    c.drawString(SAFE_LEFT + 8, score_y + score_box_height - 18, "SCORE DU JOUR")
    c.setStrokeColor(COLOR_DARK_GRAY)
    c.setLineWidth(0.75)
    c.rect(SAFE_LEFT, score_y, CONTENT_WIDTH, score_box_height, stroke=1, fill=0)
    
    # Separator line under title
    c.line(SAFE_LEFT + 6, score_y + score_box_height - 22, 
           SAFE_RIGHT - 6, score_y + score_box_height - 22)
    
    # Star boxes with proper vertical centering
    box_size = 25
    star_vertical_center = score_y + score_box_height / 2  # Precise vertical center
    for i in range(5):
        box_x = SAFE_LEFT + 8 + i * (box_size + 6)  # Added horizontal padding
        c.setStrokeColor(COLOR_DARK_GRAY)
        c.setLineWidth(0.5)
        c.rect(box_x, score_y + 5, box_size, box_size, stroke=1, fill=0)
        # Center stars precisely in the middle of each box vertically
        draw_star_icon(c, box_x + box_size / 2, star_vertical_center, 9)
    
    reminder_y = score_y - 15
    draw_section_box(c, SAFE_LEFT, reminder_y - 45, CONTENT_WIDTH, 45,
                     "RAPPEL", lined=True, num_lines=2)
    
    notes_y = reminder_y - 60
    c.setFont(FONT_BOLD, BODY_SIZE)
    c.setFillColor(COLOR_FOOTBALL_TEXT)  # Pure black for title
    c.drawString(SAFE_LEFT + 8, notes_y + 10, "NOTES")
    c.setStrokeColor(COLOR_DARK_GRAY)
    c.setLineWidth(0.75)
    notes_box_height = 100
    c.rect(SAFE_LEFT, notes_y - notes_box_height, CONTENT_WIDTH, notes_box_height,
           stroke=1, fill=0)
    c.setLineWidth(0.25)
    num_note_lines = 8
    line_spacing = (notes_box_height - 25) / num_note_lines
    for i in range(num_note_lines):
        line_y = notes_y - 18 - i * line_spacing
        c.setStrokeColor(COLOR_LIGHT_GRAY)
        c.line(SAFE_LEFT + 8, line_y, SAFE_RIGHT - 8, line_y)
    
    # Quote - Raised away from bottom trim/bleed margin
    quote_y = notes_y - notes_box_height - 25  # Raised by 10pt
    quote = get_football_quote(day_index)
    c.setFont(FONT_OBLIQUE, SMALL_SIZE)
    c.setFillColor(COLOR_MEDIUM_GRAY)
    c.drawCentredString(PAGE_WIDTH / 2, quote_y, f'"{quote}"')
    draw_star_icon(c, SAFE_LEFT + 20, quote_y - 15, 10)
    draw_star_icon(c, SAFE_RIGHT - 20, quote_y - 15, 10)
    
    draw_footer(c, page_number, is_inside)
    c.showPage()
    return page_number + 1


def generate_daily_pages(c, start_page):
    current_page = start_page
    day_index = 0
    current = START_DATE
    while current <= END_DATE:
        current_page = draw_daily_page(c, current, current_page, day_index)
        current += timedelta(days=1)
        day_index += 1
    return current_page


def main():
    output_filename = "agenda_scolaire_2026_2027.pdf"
    print(f"Creation de l'Agenda Scolaire 2026-2027...")
    print(f"Format: {PAGE_WIDTH_CM:.2f} x {PAGE_HEIGHT_CM:.2f} cm (avec bleed)")
    print(f"Trim size: {TRIM_WIDTH_CM} x {TRIM_HEIGHT_CM} cm")
    print(f"Generation du PDF en cours...")
    c = create_document(output_filename)
    page_num = draw_title_page(c)
    print(f"  Page de titre (page {page_num - 1})")
    page_num = draw_profile_page(c)
    print(f"  Informations personnelles (page {page_num - 1})")
    page_num = draw_calendars(c)
    print(f"  Calendriers annuels (pages jusqu'a {page_num - 1})")
    page_num = draw_holidays_page(c)
    print(f"  Vacances scolaires (page {page_num - 1})")
    page_num = draw_timetable_page(c, 1, page_num)
    print(f"  Emploi du temps S1 (page {page_num - 1})")
    page_num = draw_timetable_page(c, 2, page_num)
    print(f"  Emploi du temps S2 (page {page_num - 1})")
    page_num = draw_contacts_page(c, page_num)
    print(f"  Contacts importants (page {page_num - 1})")
    page_num = draw_goals_page(c, page_num)
    print(f"  Objectifs de l'annee (page {page_num - 1})")
    print(f"  Generation des pages quotidiennes...")
    final_page = generate_daily_pages(c, page_num)
    c.save()
    total_days = (END_DATE - START_DATE).days + 1
    print(f"\nAgenda genere avec succes !")
    print(f"   Fichier: {output_filename}")
    print(f"   Periode: {START_DATE.strftime('%d/%m/%Y')} au {END_DATE.strftime('%d/%m/%Y')}")
    print(f"   Nombre de jours: {total_days}")
    print(f"   Total pages: {final_page - 1}")
    print(f"\n   Specifications KDP:")
    print(f"   - Format: 6\" x 9\" (15.24 x 22.86 cm)")
    print(f"   - Bleed: 0.125\" (3.2 mm)")
    print(f"   - Marge interieure: 0.50\" (1.27 cm)")
    print(f"   - Marge exterieure: 0.375\" (0.95 cm)")


if __name__ == "__main__":
    main()
