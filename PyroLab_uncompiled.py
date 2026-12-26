import pygame
import random
import math
import sys
import json
import os

pygame.init()


VW, VH = 1360, 820
screen = pygame.display.set_mode((VW, VH), pygame.RESIZABLE)
pygame.display.set_caption("Pyro Lab")
clock = pygame.time.Clock()


canvas = pygame.Surface((VW, VH))

def _f(name, size, bold=False):
    try: return pygame.font.SysFont(name, size, bold=bold)
    except: return pygame.font.Font(None, size + 2)

font_xs = _f("consolas", 11)
font_sm = _f("consolas", 13)
font_md = _f("consolas", 15, True)
font_lg = _f("consolas", 18, True)
font_xl = _f("consolas", 24, True)

BG_TOP, BG_BOT = (30, 32, 36), (20, 22, 26)
PANEL_BG, PANEL_BORDER = (42, 45, 50), (70, 75, 85)
DROP_BG, DROP_BORDER = (35, 38, 42), (80, 85, 95)
TEXT, TEXT_DIM = (230, 230, 235), (150, 155, 165)
ACCENT = (255, 180, 80)
GOOD, MID, BAD = (120, 220, 120), (230, 200, 100), (220, 90, 90)

COMPONENTS = [
    {"id":"KNO3","name":"KNO₃ нитрат калия","type":"oxidizer","energy":2.0,"oxygen":8.0,"flame":"#ffffff","color":(230,230,235),"burn":1.0,"ignite":0.55,"temp_ignite":180,"temp_normal":400,"temp_max":600,"heat_time":2.0},
    {"id":"NaNO3","name":"NaNO₃ нитрат натрия","type":"oxidizer","energy":2.0,"oxygen":7.5,"flame":"#ffee88","color":(215,215,220),"burn":1.0,"ignite":0.55,"temp_ignite":180,"temp_normal":400,"temp_max":600,"heat_time":2.0},
    {"id":"KClO3","name":"KClO₃ хлорат калия","type":"oxidizer","energy":3.0,"oxygen":10.0,"flame":"#ffffff","color":(245,245,250),"burn":1.4,"ignite":0.7,"temp_ignite":150,"temp_normal":500,"temp_max":750,"heat_time":1.5},
    {"id":"KClO4","name":"KClO₄ перхлорат калия","type":"oxidizer","energy":3.2,"oxygen":11.0,"flame":"#ffffff","color":(250,250,255),"burn":1.3,"ignite":0.7,"temp_ignite":160,"temp_normal":520,"temp_max":780,"heat_time":1.6},
    {"id":"KMnO4","name":"KMnO₄ перманганат","type":"oxidizer","energy":3.5,"oxygen":9.0,"flame":"#ff66cc","color":(150,50,150),"burn":1.3,"ignite":0.6,"temp_ignite":140,"temp_normal":550,"temp_max":800,"heat_time":1.4},
    {"id":"NH4NO3","name":"NH₄NO₃ аммиач. селитра","type":"oxidizer","energy":2.5,"oxygen":6.5,"flame":"#ffdd66","color":(240,240,235),"burn":0.8,"ignite":0.5,"temp_ignite":200,"temp_normal":380,"temp_max":550,"heat_time":2.2},
    {"id":"BaNO3","name":"Ba(NO₃)₂ нитрат бария","type":"oxidizer","energy":2.2,"oxygen":7.0,"flame":"#aaffaa","color":(230,240,230),"burn":1.0,"ignite":0.5,"temp_ignite":190,"temp_normal":400,"temp_max":600,"heat_time":2.0},
    {"id":"SrNO3","name":"Sr(NO₃)₂ нитрат стронция","type":"oxidizer","energy":2.2,"oxygen":7.0,"flame":"#ff4466","color":(240,230,230),"burn":1.0,"ignite":0.5,"temp_ignite":190,"temp_normal":400,"temp_max":600,"heat_time":2.0},
    {"id":"H2O2","name":"H₂O₂ пероксид (30%)","type":"oxidizer","energy":2.8,"oxygen":9.0,"flame":"#aaddff","color":(200,230,250),"burn":1.2,"ignite":0.65,"temp_ignite":80,"temp_normal":150,"temp_max":250,"heat_time":1.0},
    {"id":"KNO2","name":"KNO₂ нитрит калия","type":"oxidizer","energy":2.0,"oxygen":6.0,"flame":"#ffdd88","color":(230,225,200),"burn":1.0,"ignite":0.5,"temp_ignite":180,"temp_normal":380,"temp_max":560,"heat_time":2.0},
    {"id":"NH4ClO4","name":"NH₄ClO₄ перхлорат аммония","type":"oxidizer","energy":3.3,"oxygen":10.5,"flame":"#ffffff","color":(250,250,250),"burn":1.3,"ignite":0.65,"temp_ignite":160,"temp_normal":540,"temp_max":800,"heat_time":1.5},
    {"id":"sugar","name":"Сахар (сахароза)","type":"fuel","energy":5.0,"oxygen":0.0,"flame":"#ffcc66","color":(250,240,200),"burn":1.0,"ignite":0.35,"temp_ignite":250,"temp_normal":350,"temp_max":600,"heat_time":3.5},
    {"id":"alcohol","name":"Спирт (этанол)","type":"fuel","energy":6.5,"oxygen":0.0,"flame":"#4f9dff","color":(120,180,250),"burn":1.8,"ignite":0.85,"temp_ignite":60,"temp_normal":120,"temp_max":250,"heat_time":2.5},
    {"id":"methanol","name":"Метанол","type":"fuel","energy":6.0,"oxygen":0.0,"flame":"#5599ff","color":(140,200,250),"burn":1.9,"ignite":0.9,"temp_ignite":50,"temp_normal":110,"temp_max":230,"heat_time":2.5},
    {"id":"acetone","name":"Ацетон","type":"fuel","energy":6.8,"oxygen":0.0,"flame":"#66aaff","color":(200,220,240),"burn":2.0,"ignite":0.92,"temp_ignite":45,"temp_normal":100,"temp_max":220,"heat_time":2.2},
    {"id":"gasoline","name":"Бензин","type":"fuel","energy":8.5,"oxygen":0.0,"flame":"#ffaa33","color":(220,180,120),"burn":1.6,"ignite":0.9,"temp_ignite":50,"temp_normal":200,"temp_max":400,"heat_time":2.0},
    {"id":"sulfur","name":"Сера","type":"fuel","energy":4.5,"oxygen":0.0,"flame":"#4466ff","color":(230,220,80),"burn":1.1,"ignite":0.4,"temp_ignite":220,"temp_normal":250,"temp_max":450,"heat_time":3.0},
    {"id":"charcoal","name":"Уголь (углерод)","type":"fuel","energy":6.0,"oxygen":0.0,"flame":"#ff7722","color":(40,40,40),"burn":0.9,"ignite":0.3,"temp_ignite":300,"temp_normal":400,"temp_max":700,"heat_time":3.5},
    {"id":"paper","name":"Бумага (целлюлоза)","type":"fuel","energy":4.0,"oxygen":0.0,"flame":"#ffaa44","color":(230,210,160),"burn":1.2,"ignite":0.55,"temp_ignite":230,"temp_normal":300,"temp_max":500,"heat_time":2.5},
    {"id":"paraffin","name":"Парафин","type":"fuel","energy":7.0,"oxygen":0.0,"flame":"#ffbb55","color":(240,235,220),"burn":0.7,"ignite":0.4,"temp_ignite":200,"temp_normal":280,"temp_max":480,"heat_time":3.0},
    {"id":"glyc","name":"Глицерин","type":"fuel","energy":5.5,"oxygen":0.0,"flame":"#88ccff","color":(200,230,255),"burn":1.0,"ignite":0.6,"temp_ignite":180,"temp_normal":250,"temp_max":450,"heat_time":2.5},
    {"id":"nitrocell","name":"Нитроцеллюлоза","type":"fuel","energy":8.5,"oxygen":2.0,"flame":"#ffcc44","color":(240,230,200),"burn":2.2,"ignite":0.95,"temp_ignite":150,"temp_normal":800,"temp_max":1200,"heat_time":1.0},
    {"id":"rosin","name":"Канифоль","type":"fuel","energy":6.2,"oxygen":0.0,"flame":"#ff9933","color":(220,180,120),"burn":0.8,"ignite":0.45,"temp_ignite":220,"temp_normal":300,"temp_max":520,"heat_time":3.0},
    {"id":"tar","name":"Деготь/смола","type":"fuel","energy":7.5,"oxygen":0.0,"flame":"#ff6622","color":(60,40,30),"burn":0.6,"ignite":0.25,"temp_ignite":250,"temp_normal":350,"temp_max":600,"heat_time":3.5},
    {"id":"starch","name":"Крахмал","type":"fuel","energy":4.5,"oxygen":0.0,"flame":"#ffbb66","color":(245,240,225),"burn":1.1,"ignite":0.4,"temp_ignite":240,"temp_normal":300,"temp_max":500,"heat_time":3.0},
    {"id":"wax","name":"Воск","type":"fuel","energy":6.8,"oxygen":0.0,"flame":"#ffb855","color":(250,240,210),"burn":0.75,"ignite":0.5,"temp_ignite":190,"temp_normal":280,"temp_max":480,"heat_time":3.0},
    {"id":"cotton","name":"Хлопок (вата)","type":"fuel","energy":4.8,"oxygen":0.0,"flame":"#ffcc77","color":(250,250,240),"burn":1.5,"ignite":0.75,"temp_ignite":220,"temp_normal":280,"temp_max":480,"heat_time":2.0},
    {"id":"magnesium_ribbon","name":"Магниевая лента","type":"fuel","energy":8.0,"oxygen":0.0,"flame":"#ffffff","color":(230,230,240),"burn":1.5,"ignite":0.75,"temp_ignite":300,"temp_normal":2500,"temp_max":3100,"heat_time":3.5},
    {"id":"cellulose","name":"Целлюлоза (вата)","type":"fuel","energy":4.6,"oxygen":0.0,"flame":"#ffbb55","color":(240,235,215),"burn":1.3,"ignite":0.6,"temp_ignite":230,"temp_normal":300,"temp_max":500,"heat_time":2.8},
    {"id":"NaCl","name":"NaCl натрий (жёлтый)","type":"salt","energy":0.0,"oxygen":0.0,"flame":"#ffd700","color":(255,215,0),"burn":0.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":500,"temp_max":800,"heat_time":2.0},
    {"id":"KCl","name":"KCl калий (фиолет.)","type":"salt","energy":0.0,"oxygen":0.0,"flame":"#c77dff","color":(200,125,255),"burn":0.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":500,"temp_max":800,"heat_time":2.0},
    {"id":"CuSO4","name":"CuSO₄ медь (бирюза)","type":"salt","energy":0.0,"oxygen":0.0,"flame":"#00e5ff","color":(0,229,255),"burn":0.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":500,"temp_max":800,"heat_time":2.0},
    {"id":"CuCl2","name":"CuCl₂ медь (синий)","type":"salt","energy":0.0,"oxygen":0.0,"flame":"#1e90ff","color":(50,140,255),"burn":0.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":500,"temp_max":800,"heat_time":2.0},
    {"id":"SrCl2","name":"SrCl₂ стронций (красн.)","type":"salt","energy":0.0,"oxygen":0.0,"flame":"#ff2244","color":(255,50,80),"burn":0.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":500,"temp_max":800,"heat_time":2.0},
    {"id":"BaCl2","name":"BaCl₂ барий (зелёный)","type":"salt","energy":0.0,"oxygen":0.0,"flame":"#84cc16","color":(160,230,60),"burn":0.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":500,"temp_max":800,"heat_time":2.0},
    {"id":"CaCl2","name":"CaCl₂ кальций (оранж.)","type":"salt","energy":0.0,"oxygen":0.0,"flame":"#ff8c42","color":(255,140,66),"burn":0.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":500,"temp_max":800,"heat_time":2.0},
    {"id":"LiCl","name":"LiCl литий (малина)","type":"salt","energy":0.0,"oxygen":0.0,"flame":"#ff3b6b","color":(255,80,120),"burn":0.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":500,"temp_max":800,"heat_time":2.0},
    {"id":"Na3AlF6","name":"Криолит (жёлто-оранж.)","type":"salt","energy":0.0,"oxygen":0.0,"flame":"#ffa500","color":(230,200,150),"burn":0.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":500,"temp_max":800,"heat_time":2.0},
    {"id":"Cu(NO3)2","name":"Cu(NO₃)₂ медь (зелёный)","type":"salt","energy":0.0,"oxygen":0.0,"flame":"#22ff88","color":(80,200,120),"burn":0.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":500,"temp_max":800,"heat_time":2.0},
    {"id":"Mg","name":"Mg магний","type":"metal","energy":9.5,"oxygen":0.0,"flame":"#ffffff","color":(240,240,240),"burn":1.6,"ignite":0.7,"temp_ignite":450,"temp_normal":2500,"temp_max":3100,"heat_time":3.5},
    {"id":"Al","name":"Al алюминий","type":"metal","energy":8.5,"oxygen":0.0,"flame":"#ffffee","color":(200,200,210),"burn":1.3,"ignite":0.55,"temp_ignite":500,"temp_normal":2200,"temp_max":3000,"heat_time":4.0},
    {"id":"Fe","name":"Fe железо","type":"metal","energy":5.0,"oxygen":0.0,"flame":"#ffb347","color":(170,160,150),"burn":1.0,"ignite":0.3,"temp_ignite":600,"temp_normal":2000,"temp_max":2700,"heat_time":5.0},
    {"id":"Ti","name":"Ti титан","type":"metal","energy":9.0,"oxygen":0.0,"flame":"#ffffff","color":(190,190,200),"burn":1.4,"ignite":0.6,"temp_ignite":550,"temp_normal":2400,"temp_max":3200,"heat_time":4.0},
    {"id":"Zn","name":"Zn цинк","type":"metal","energy":6.0,"oxygen":0.0,"flame":"#aaffaa","color":(180,190,200),"burn":1.1,"ignite":0.4,"temp_ignite":500,"temp_normal":1200,"temp_max":1800,"heat_time":4.5},
    {"id":"Cu","name":"Cu медь (стружка)","type":"metal","energy":5.5,"oxygen":0.0,"flame":"#33dd88","color":(200,120,60),"burn":1.0,"ignite":0.35,"temp_ignite":550,"temp_normal":1500,"temp_max":2200,"heat_time":5.0},
    {"id":"Sb","name":"Sb сурьма","type":"metal","energy":6.5,"oxygen":0.0,"flame":"#ffcc88","color":(150,150,160),"burn":1.0,"ignite":0.4,"temp_ignite":450,"temp_normal":1000,"temp_max":1500,"heat_time":4.5},
    {"id":"B","name":"B бор","type":"metal","energy":8.0,"oxygen":0.0,"flame":"#88ff88","color":(80,60,40),"burn":1.2,"ignite":0.5,"temp_ignite":500,"temp_normal":2000,"temp_max":2800,"heat_time":4.0},
    {"id":"Na","name":"Na натрий (металл)","type":"metal","energy":7.0,"oxygen":0.0,"flame":"#ffd700","color":(220,220,200),"burn":1.8,"ignite":0.95,"temp_ignite":100,"temp_normal":800,"temp_max":1200,"heat_time":2.0},
    {"id":"MnO2","name":"MnO₂ катализатор","type":"catalyst","energy":0.0,"oxygen":2.0,"flame":"#888888","color":(60,60,60),"burn":1.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":200,"temp_max":400,"heat_time":1.0},
    {"id":"Fe2O3","name":"Fe₂O₃ катализатор","type":"catalyst","energy":0.0,"oxygen":1.5,"flame":"#aa4400","color":(150,60,30),"burn":1.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":200,"temp_max":400,"heat_time":1.0},
    {"id":"CuO","name":"CuO оксид меди","type":"catalyst","energy":0.0,"oxygen":2.5,"flame":"#33ccaa","color":(30,30,30),"burn":1.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":200,"temp_max":400,"heat_time":1.0},
    {"id":"H2SO4","name":"H₂SO₄ серная кислота","type":"acid","energy":0.0,"oxygen":0.0,"flame":"#dddddd","color":(230,230,200),"burn":0.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":150,"temp_max":300,"heat_time":2.5},
    {"id":"HCl","name":"HCl соляная кислота","type":"acid","energy":0.0,"oxygen":0.0,"flame":"#dddddd","color":(220,230,240),"burn":0.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":150,"temp_max":300,"heat_time":2.5},
    {"id":"HNO3","name":"HNO₃ азотная кислота","type":"acid","energy":1.5,"oxygen":3.0,"flame":"#ffaa44","color":(240,230,180),"burn":1.0,"ignite":0.3,"temp_ignite":150,"temp_normal":150,"temp_max":300,"heat_time":2.5},
    {"id":"NaOH","name":"NaOH гидроксид натрия","type":"base","energy":0.0,"oxygen":0.0,"flame":"#dddddd","color":(230,230,230),"burn":0.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":150,"temp_max":300,"heat_time":2.5},
    {"id":"KOH","name":"KOH гидроксид калия","type":"base","energy":0.0,"oxygen":0.0,"flame":"#dddddd","color":(230,230,230),"burn":0.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":150,"temp_max":300,"heat_time":2.5},
    {"id":"water","name":"Вода (H₂O)","type":"inhibitor","energy":0.0,"oxygen":0.0,"flame":"#3b82f6","color":(60,130,250),"burn":1.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":100,"temp_max":150,"heat_time":5.0},
    {"id":"sand","name":"Песок (SiO₂)","type":"inhibitor","energy":0.0,"oxygen":0.0,"flame":"#ccbb88","color":(200,180,130),"burn":1.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":100,"temp_max":150,"heat_time":5.0},
    {"id":"NaHCO3","name":"NaHCO₃ сода (гасит)","type":"inhibitor","energy":0.0,"oxygen":0.0,"flame":"#dddddd","color":(240,240,235),"burn":1.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":100,"temp_max":150,"heat_time":5.0},
    {"id":"rust","name":"Ржавчина (Fe₂O₃·H₂O)","type":"catalyst","energy":0.0,"oxygen":1.0,"flame":"#aa4400","color":(150,60,30),"burn":1.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":200,"temp_max":400,"heat_time":1.0,"crafted":True},
    {"id":"black_powder","name":"Чёрный порох","type":"fuel","energy":7.5,"oxygen":4.0,"flame":"#ffaa44","color":(50,50,50),"burn":1.8,"ignite":0.85,"temp_ignite":200,"temp_normal":1200,"temp_max":1800,"heat_time":1.5,"crafted":True},
    {"id":"thermite","name":"Термит (Fe₂O₃+Al)","type":"fuel","energy":9.5,"oxygen":0.0,"flame":"#ffffff","color":(120,60,40),"burn":1.5,"ignite":0.6,"temp_ignite":1200,"temp_normal":3000,"temp_max":4000,"heat_time":5.0,"crafted":True},
    {"id":"caramel","name":"Карамель (KNO₃+сахар)","type":"fuel","energy":5.5,"oxygen":3.5,"flame":"#ffcc66","color":(230,180,90),"burn":1.3,"ignite":0.6,"temp_ignite":180,"temp_normal":600,"temp_max":900,"heat_time":2.0,"crafted":True},
    {"id":"saltpeter_mix","name":"Дымный порох","type":"fuel","energy":6.5,"oxygen":3.0,"flame":"#ffbb66","color":(60,60,60),"burn":1.6,"ignite":0.7,"temp_ignite":210,"temp_normal":900,"temp_max":1400,"heat_time":1.8,"crafted":True},
    {"id":"hydroxide_solution","name":"Щёлочь (раствор)","type":"inhibitor","energy":0.0,"oxygen":0.0,"flame":"#dddddd","color":(200,220,240),"burn":1.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":100,"temp_max":150,"heat_time":5.0,"crafted":True},
    {"id":"table_salt","name":"Поваренная соль","type":"salt","energy":0.0,"oxygen":0.0,"flame":"#ffd700","color":(240,240,240),"burn":0.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":500,"temp_max":800,"heat_time":2.0,"crafted":True},
    {"id":"sulfate","name":"Сульфат (соль)","type":"salt","energy":0.0,"oxygen":0.0,"flame":"#c77dff","color":(200,200,220),"burn":0.0,"ignite":0.0,"temp_ignite":9999,"temp_normal":500,"temp_max":800,"heat_time":2.0,"crafted":True},
    {"id":"alum_thermite","name":"Алюмотермит (CuO+Al)","type":"fuel","energy":9.0,"oxygen":0.0,"flame":"#ffffee","color":(180,120,60),"burn":1.6,"ignite":0.6,"temp_ignite":1100,"temp_normal":2800,"temp_max":3800,"heat_time":5.0,"crafted":True},
]

COMP_BY_ID = {c["id"]: c for c in COMPONENTS}

TEMP_MODS = {
    "oxidizer": (1.7, 1.7, 1.1),
    "inhibitor": (0.8, 0.8, 3.0),
    "catalyst": (1.0, 1.0, 0.9),
    "acid": (1.4, 1.4, 1.8),
    "base": (1.4, 1.4, 1.8),
    "fuel": (1.0, 1.0, 1.0),
    "metal": (1.0, 1.0, 1.0),
    "salt": (1.0, 1.0, 1.0),
}

METAL_IGNITE_FRACTION = 0.25

BASE_MASS = {
    "oxidizer": 25, "fuel": 20, "salt": 10, "metal": 15,
    "catalyst": 8, "inhibitor": 40, "acid": 30, "base": 30,
}

def component_mass(comp, count=1):
    return BASE_MASS.get(comp["type"], 15) * count

REACTIONS = {
    ("water","Mg"):(0.15,"Mg + H₂O — гаснет"),
    ("water","Ti"):(0.20,"Ti + H₂O — плохо"),
    ("water","Al"):(0.25,"Al + H₂O — пассивация"),
    ("water","H2SO4"):(0.30,"разогрев, разбрызгивание"),
    ("water","NaOH"):(0.40,"экзотермика"),
    ("H2SO4","NaOH"):(0.10,"кислота + основание"),
    ("H2SO4","KOH"):(0.10,"нейтрализация"),
    ("HCl","NaOH"):(0.10,"нейтрализация"),
    ("HCl","KOH"):(0.10,"нейтрализация"),
    ("HCl","NaHCO3"):(0.20,"бурное выделение CO₂"),
    ("H2SO4","NaHCO3"):(0.20,"выделение CO₂"),
    ("HNO3","NaOH"):(0.15,"нейтрализация"),
    ("NaHCO3","alcohol"):(0.50,"частичное гашение"),
    ("water","Na"):(0.05,"Na + H₂O → взрыв!"),
    ("water","saltpeter_mix"):(0.05,"вода мочит дымный порох"),
    ("water","black_powder"):(0.03,"вода мочит чёрный порох"),
    ("water","caramel"):(0.05,"вода растворяет карамель"),
    ("water","thermite"):(0.10,"вода не помогает термиту"),
    ("water","alum_thermite"):(0.10,"вода не помогает алюмотермиту"),
    ("water","nitrocell"):(0.20,"вода гасит нитроцеллюлозу"),
    ("water","magnesium_ribbon"):(0.15,"Mg + H₂O — гаснет"),
    ("KNO3","sugar"):(2.0,"Дымный порох (карамель)"),
    ("KNO3","charcoal"):(2.0,"Основа чёрного пороха"),
    ("KNO3","sulfur"):(1.8,"Сера усиливает воспламенение"),
    ("KClO3","sugar"):(2.2,"Хлорат + сахар — бурно"),
    ("KClO3","sulfur"):(2.0,"Хлорат + сера — опасно!"),
    ("KClO3","rosin"):(2.0,"Хлорат + канифоль"),
    ("KClO4","Al"):(2.2,"Ракетное топливо"),
    ("KClO4","Mg"):(2.0,"Перхлорат магния"),
    ("NH4ClO4","Al"):(2.3,"Твёрдое ракетное топливо"),
    ("KMnO4","glyc"):(2.5,"Самовоспламенение!"),
    ("KMnO4","sugar"):(2.0,"Бурная реакция"),
    ("KMnO4","H2SO4"):(1.8,"Марганцовый ангидрид"),
    ("KMnO4","H2O2"):(1.5,"Бурное выделение O₂"),
    ("H2O2","MnO2"):(2.0,"Каталитическое разложение"),
    ("H2O2","Fe2O3"):(1.6,"Ускоренное разложение"),
    ("H2O2","CuO"):(1.7,"Ускоренное разложение"),
    ("HNO3","Mg"):(1.8,"Азотная + магний"),
    ("HNO3","charcoal"):(1.5,"Окисление угля"),
    ("H2SO4","sugar"):(1.4,"Обугливание сахара"),
    ("H2SO4","starch"):(1.4,"Обугливание крахмала"),
    ("Al","Fe2O3"):(2.5,"Термит!"),
    ("Al","CuO"):(2.4,"Термит Al + CuO"),
    ("Mg","Fe2O3"):(2.0,"Магний + оксид железа"),
    ("Ti","CuO"):(2.0,"Титан + оксид меди"),
    ("Mg","KClO4"):(2.2,"Ракетное топливо"),
    ("Mg","KNO3"):(1.9,"Магниевая вспышка"),
    ("Mg","KClO3"):(2.1,"Очень бурно"),
    ("Ti","KClO4"):(2.0,"Титановая искра"),
    ("B","KNO3"):(1.9,"Бор + нитрат"),
    ("B","KClO3"):(2.0,"Бор + хлорат"),
    ("Sb","KNO3"):(1.6,"Сурьма + нитрат"),
    ("Zn","sulfur"):(1.6,"ZnS — вспышка"),
    ("Al","sulfur"):(1.5,"Al₂S₃ — бурно"),
    ("nitrocell","alcohol"):(1.4,"Нитроцеллюлоза в спирте"),
    ("tar","KNO3"):(1.7,"Смола + нитрат"),
    ("paraffin","KNO3"):(1.5,"Парафин + нитрат"),
    ("rosin","KNO3"):(1.6,"Канифоль + нитрат"),
    ("charcoal","sulfur"):(1.5,"Основа чёрного пороха"),
    ("acetone","KMnO4"):(1.8,"Ацетон + перманганат"),
    ("gasoline","KNO3"):(1.7,"Бензин + нитрат"),
    ("cotton","KNO3"):(1.6,"Вата + нитрат — дымный"),
    ("magnesium_ribbon","KNO3"):(1.7,"Магний + нитрат"),
}

def get_reaction(a, b):
    if (a,b) in REACTIONS: return REACTIONS[(a,b)]
    if (b,a) in REACTIONS: return REACTIONS[(b,a)]
    return None

def compute_compatibility(mixture):
    if len(mixture) < 2: return 10.0, [], 1.0
    ids = [c["id"] for c in mixture]
    total_mult = 1.0; messages = []; pair_count = 0
    n = len(ids)
    for i in range(n):
        for j in range(i+1, n):
            pair_count += 1
            r = get_reaction(ids[i], ids[j])
            if r:
                m, msg = r
                total_mult *= m
                if msg and msg not in messages: messages.append(msg)
    avg = total_mult ** (1.0/max(1,pair_count))
    if avg <= 0.1: score = 1.0
    elif avg >= 3.0: score = 10.0
    else:
        lm = math.log10(0.1); lx = math.log10(3.0); lv = math.log10(avg)
        score = 1.0 + 9.0*(lv-lm)/(lx-lm)
    return max(1.0, min(10.0, score)), messages, total_mult

AUTO_IGNITE = {
    frozenset({"KMnO4","glyc"}):  "Самовоспламенение KMnO₄+глицерин!",
    frozenset({"KMnO4","alcohol"}):"Вспышка! KMnO₄+спирт",
    frozenset({"KMnO4","acetone"}):"Вспышка! KMnO₄+ацетон",
    frozenset({"Na","water"}):     "💥 Na + H₂O → взрыв!",
    frozenset({"H2O2","MnO2"}):    "Бурное разложение H₂O₂!",
    frozenset({"HNO3","Mg"}):      "Бурная реакция HNO₃+Mg",
}

def check_auto_ignite(pile):
    ids = set(c["id"] for c in pile.mixture)
    for combo, msg in AUTO_IGNITE.items():
        if combo.issubset(ids):
            pile.mixed = True
            compat, msgs, _ = compute_compatibility(pile.mixture)
            pile.compat = compat; pile.messages = msgs
            pile.status = "⚡ " + msg[:26]
            return True
    return False

CRAFT_RECIPES = {
    frozenset({"Fe","H2O2"}):("rust","Окисление железа → ржавчина"),
    frozenset({"Fe","water"}):("rust","Медленное ржавление"),
    frozenset({"Na","water"}):("hydroxide_solution","Na + H₂O → щёлочь"),
    frozenset({"NaOH","HCl"}):("table_salt","Нейтрализация → соль"),
    frozenset({"KOH","H2SO4"}):("sulfate","Нейтрализация → сульфат"),
    frozenset({"KNO3","sugar"}):("caramel","Карамель (топливо)"),
    frozenset({"KNO3","sulfur","charcoal"}):("black_powder","Чёрный порох!"),
    frozenset({"KNO3","sulfur"}):("saltpeter_mix","Дымный порох"),
    frozenset({"Fe2O3","Al"}):("thermite","Термит!"),
    frozenset({"CuO","Al"}):("alum_thermite","Алюмотермит!"),
    frozenset({"Fe2O3","Mg"}):("thermite","Магний-термит"),
}

def try_craft(mixture):
    ids_set = set(c["id"] for c in mixture)
    for recipe_set, (new_id, desc) in CRAFT_RECIPES.items():
        if recipe_set.issubset(ids_set):
            new_mix = list(mixture)
            for ing in recipe_set:
                for k, c in enumerate(new_mix):
                    if c["id"] == ing:
                        new_mix.pop(k); break
            new_comp = COMP_BY_ID.get(new_id)
            if new_comp:
                new_mix.append(new_comp)
                return new_mix, new_comp["name"], desc
    return None, None, None

MAX_PILES = 6

class Pile:
    def __init__(self, slot):
        self.slot = slot
        self.mixture = []
        self.mixed = False
        self.ignited = False
        self.exploded = False
        self.flames = []; self.sparks = []; self.smoke = []
        self.glow_alpha = 0
        self.burn_time = 0; self.max_burn_time = 0
        self.power = 0.0; self.compat = 10.0
        self.messages = []
        self.status = ""
        self.rect = pygame.Rect(0,0,0,0)
        self.burning_single = None
        self.messages_colors = ["#ff8c42","#ffcc66"]
        self.temp = 20.0
        self.gas_emit_timer = 0.0
        self.heat_elapsed = 0.0

    def reset(self):
        saved_rect = self.rect
        self.mixture = []
        self.mixed = False
        self.ignited = False
        self.exploded = False
        self.flames = []; self.sparks = []; self.smoke = []
        self.glow_alpha = 0
        self.burn_time = 0; self.max_burn_time = 0
        self.power = 0.0; self.compat = 10.0
        self.messages = []
        self.status = ""
        self.burning_single = None
        self.messages_colors = ["#ff8c42","#ffcc66"]
        self.temp = 20.0
        self.gas_emit_timer = 0.0
        self.heat_elapsed = 0.0
        self.rect = saved_rect

class GasCloud:
    def __init__(self, x, y, color, amount=1.0):
        self.x = x; self.y = y
        self.color = color
        self.amount = amount
        self.vx = random.uniform(-20, 20)
        self.vy = random.uniform(-30, -8)
        self.radius = 25
        self.life = 0
        self.max_life = random.uniform(3.5, 6.0)

class State:
    def __init__(self):
        self.piles = [Pile(i) for i in range(MAX_PILES)]
        self.active_pile = 0
        self.scroll_offset = 0
        self.max_power = 0.0
        self.explosions = 0
        self.achievements = set()
        self.shake = 0.0
        self.flash_alpha = 0
        self.gases = []
        self.visible_slots = 1

    @property
    def current(self): return self.piles[self.active_pile]

S = State()

LEFT_PANEL = pygame.Rect(20, 80, 320, VH - 160)
RIGHT_PANEL = pygame.Rect(VW - 340, 80, 320, VH - 160)
GRID_X, GRID_Y = 360, 100
SLOT_W, SLOT_H, SLOT_GAP = 210, 210, 16

BTN_Y = GRID_Y + 2 * SLOT_H + SLOT_GAP + 12
BTN_MIX = pygame.Rect(GRID_X, BTN_Y, 130, 40)
BTN_IGNITE = pygame.Rect(GRID_X + 145, BTN_Y, 130, 40)
BTN_IGNITE_ALL = pygame.Rect(GRID_X + 290, BTN_Y, 140, 40)
BTN_RESET = pygame.Rect(GRID_X + 445, BTN_Y, 120, 40)

BTN_ADD_SLOT = pygame.Rect(GRID_X + 340, BTN_Y + 50, 140, 40)

ITEM_HEIGHT = 30
VISIBLE_ITEMS = (LEFT_PANEL.height - 60) // ITEM_HEIGHT

def update_slot_rects():
    for i in range(MAX_PILES):
        if i < S.visible_slots:
            col = i % 3
            row = i // 3
            x = GRID_X + col * (SLOT_W + SLOT_GAP)
            y = GRID_Y + row * (SLOT_H + SLOT_GAP)
            S.piles[i].rect = pygame.Rect(x, y, SLOT_W, SLOT_H)
        else:
            S.piles[i].rect = pygame.Rect(0, 0, 0, 0)

update_slot_rects()

def to_virtual(pos):
    win_w, win_h = screen.get_size()
    scale = min(win_w / VW, win_h / VH)
    off_x = (win_w - VW * scale) / 2
    off_y = (win_h - VH * scale) / 2
    return ((pos[0] - off_x) / scale, (pos[1] - off_y) / scale)

def get_component_at(pos):
    if not LEFT_PANEL.collidepoint(pos): return None
    rel_y = pos[1] - (LEFT_PANEL.y + 42)
    idx = int(rel_y // ITEM_HEIGHT) + S.scroll_offset
    if 0 <= idx < len(COMPONENTS):
        item_y = LEFT_PANEL.y + 42 + (idx - S.scroll_offset) * ITEM_HEIGHT
        if item_y <= pos[1] <= item_y + ITEM_HEIGHT:
            return COMPONENTS[idx]
    return None

def get_pile_at(pos):
    for p in S.piles:
        if p.rect.collidepoint(pos) and p.slot < S.visible_slots: return p
    return None

def get_chip_at(pile, pos):
    chip_x = pile.rect.x + 8
    chip_y = pile.rect.y + 24
    max_w = pile.rect.width - 16
    for i, c in enumerate(pile.mixture):
        label = c["name"].split("(")[0].strip()[:14]
        text = font_xs.render(label, True, TEXT)
        cw = text.get_width() + 22
        ch = 18
        if chip_x + cw > pile.rect.x + max_w:
            chip_x = pile.rect.x + 8
            chip_y += ch + 3
        chip_rect = pygame.Rect(chip_x, chip_y, cw, ch)
        if chip_rect.collidepoint(pos):
            return i
        chip_x += cw + 3
    return None

def metal_active(comp, temp):
    if comp["type"] != "metal":
        return True
    return temp >= comp["temp_normal"] * METAL_IGNITE_FRACTION

def get_temp_profile(pile):
    if pile.burning_single:
        comps = [COMP_BY_ID.get(pile.burning_single)]
        comps = [c for c in comps if c]
    else:
        comps = pile.mixture
    active = [c for c in comps if metal_active(c, pile.temp)]
    if not active:
        return 20.0, 20.0, 1.0
    total_w = 0.0
    t_norm = 0.0; t_max = 0.0; h_time = 0.0
    for c in active:
        w = component_mass(c)
        tn = c.get("temp_normal", 300)
        tm = c.get("temp_max", 500)
        ht = c.get("heat_time", 3.0)
        mn, mm, mh = TEMP_MODS.get(c["type"], (1.0, 1.0, 1.0))
        tn *= mn; tm *= mm; ht *= mh
        t_norm += tn * w
        t_max += tm * w
        h_time += ht * w
        total_w += w
    if total_w <= 0:
        return 20.0, 20.0, 1.0
    return t_norm/total_w, t_max/total_w, h_time/total_w

def analyze_mixture(mixture, single_id=None, temp=20):
    if not mixture and not single_id: return None
    if single_id:
        comp = COMP_BY_ID.get(single_id)
        if not comp: return None
        mixture = [comp]

    mass = {"fuel":0.0,"oxidizer":0.0,"metal":0.0,"inhibitor":0.0,"water":0.0,"acid":0.0,"base":0.0}
    for c in mixture:
        m = component_mass(c)
        if c["id"] == "water":
            mass["water"] += m
            mass["inhibitor"] += m
        elif c["type"] in mass:
            mass[c["type"]] += m
        if c["type"] == "metal":
            mass["fuel"] += m

    fuel_mass_total = mass["fuel"] + mass["oxidizer"] * 0.3
    water_mass = mass["water"]
    wet_block = water_mass > 0.5 * max(fuel_mass_total, 1) and water_mass > 30

    oxygen = 0.0; fuel_energy = 0.0
    salt_colors = []; metal_colors = []
    catalyst = 0.0; inhibitor = 0.0
    burn_mult = 1.0
    fuel_count = oxidizer_count = acid_count = base_count = 0
    active_fuel = 0
    has_active_metal = False

    for c in mixture:
        t = c["type"]
        if t == "metal" and not metal_active(c, temp):
            continue
        if t=="oxidizer":
            oxygen += c["oxygen"]; fuel_energy += c["energy"]*0.3
            oxidizer_count += 1; burn_mult *= c["burn"]
        elif t=="fuel":
            fuel_energy += c["energy"]; fuel_count += 1; burn_mult *= c["burn"]
            active_fuel += 1
        elif t=="metal":
            fuel_energy += c["energy"]; fuel_count += 1; burn_mult *= c["burn"]
            metal_colors.append(c["flame"])
            active_fuel += 1
            has_active_metal = True
        elif t=="salt": salt_colors.append(c["flame"])
        elif t=="catalyst": catalyst += 1.0; oxygen += c["oxygen"]
        elif t=="inhibitor": inhibitor += 1.0
        elif t=="acid": acid_count += 1; oxygen += c["oxygen"]
        elif t=="base": base_count += 1

    if active_fuel == 0:
        return {
            "oxygen":oxygen,"fuel_energy":fuel_energy,"balance":0.0,
            "catalyst":catalyst,"inhibitor":inhibitor,"burn_rate":0.0,
            "power":0.0,"duration":0.0,"flame_colors":salt_colors or ["#ff8c42","#ffcc66"],
            "fuel_count":fuel_count,"oxidizer_count":oxidizer_count,
            "acid_count":acid_count,"base_count":base_count,
            "wet_block":wet_block,"water_mass":water_mass,"fuel_mass":fuel_mass_total,
        }

    if fuel_energy > 0 and oxygen > 0:
        ratio = oxygen/fuel_energy
        balance = max(0.0, 1.0 - abs(ratio-1.5)/1.5)
    elif oxygen == 0 and fuel_energy > 0: balance = 0.4
    else: balance = 0.0

    base_energy = fuel_energy*(0.4 + 0.6*balance)
    catalyst_boost = 1.0 + 0.25*catalyst
    inhibitor_factor = 1.0/(1.0 + 0.7*inhibitor)
    acid_base_pen = 1.0/(1.0 + 0.4*min(acid_count, base_count))

    burn_rate = burn_mult * catalyst_boost * inhibitor_factor * acid_base_pen
    burn_rate = max(0.2, min(burn_rate, 6.0))

    power = base_energy * catalyst_boost * inhibitor_factor * acid_base_pen * 2.5
    power *= (0.5 + 0.5*balance)
    power = max(0.0, min(power, 100.0))

    if temp > 200:
        power *= 1.0 + min(0.3, (temp-200)/1000)

    if wet_block:
        power *= 0.03
        burn_rate *= 0.1

    duration = max(1.5, (10.0/max(0.2,burn_rate)) + random.uniform(-0.5,0.5)) if power > 0 else 0.0
    flame_colors = salt_colors + metal_colors or ["#ff8c42","#ffcc66"]

    return {
        "oxygen":oxygen,"fuel_energy":fuel_energy,"balance":balance,
        "catalyst":catalyst,"inhibitor":inhibitor,"burn_rate":burn_rate,
        "power":power,"duration":duration,"flame_colors":flame_colors,
        "fuel_count":fuel_count,"oxidizer_count":oxidizer_count,
        "acid_count":acid_count,"base_count":base_count,
        "wet_block":wet_block,"water_mass":water_mass,"fuel_mass":fuel_mass_total,
    }

def spawn_flame(pile, intensity, colors):
    cx, cy = pile.rect.centerx, pile.rect.centery
    n = int(1 + 3*intensity)
    for _ in range(n):
        hx = random.choice(colors)
        try: r,g,b = int(hx[1:3],16),int(hx[3:5],16),int(hx[5:7],16)
        except: r,g,b = 255,150,50
        size = random.randint(8, 20)
        pile.flames.append({
            "x": cx + random.uniform(-55,55),
            "y": cy + random.uniform(-20,30),
            "size": size, "color": (r,g,b), "life": 0,
            "max_life": random.uniform(0.5,1.1)/max(0.5,intensity),
            "vy": random.uniform(-70,-35), "vx": random.uniform(-15,15),
        })

def spawn_sparks(pile, intensity, colors, big=False):
    cx, cy = pile.rect.centerx, pile.rect.centery
    n = 50 if big else int(2 + 4*intensity)
    for _ in range(n):
        hx = random.choice(colors)
        try: r,g,b = int(hx[1:3],16),int(hx[3:5],16),int(hx[5:7],16)
        except: r,g,b = 255,200,100
        speed = random.uniform(150, 400) if big else random.uniform(80, 200)
        angle = random.uniform(0, math.tau)
        pile.sparks.append({
            "x": cx, "y": cy,
            "vx": math.cos(angle)*speed,
            "vy": math.sin(angle)*speed - (60 if not big else 100),
            "life": 0, "max_life": random.uniform(0.5,1.3) if not big else random.uniform(0.8,1.6),
            "color": (r,g,b), "size": random.randint(1,2) if not big else random.randint(2,4),
        })

def spawn_smoke(pile, intensity):
    cx, cy = pile.rect.centerx, pile.rect.centery
    size = random.randint(18, 38)
    pile.smoke.append({
        "x": cx + random.uniform(-40,40),
        "y": cy + random.uniform(-15,15),
        "size": size, "life": 0,
        "max_life": random.uniform(1.8,3.0),
        "vy": random.uniform(-45,-22), "vx": random.uniform(-10,10),
        "alpha": 70,
    })

def spawn_gas(x, y, color, amount=1.0):
    S.gases.append(GasCloud(x, y, color, amount))

def update_particles(pile, dt, intensity):
    if pile.ignited and pile.burn_time < pile.max_burn_time:
        colors = pile.messages_colors
        if random.random() < 0.85: spawn_flame(pile, intensity, colors)
        if random.random() < 0.55: spawn_sparks(pile, intensity, colors)
        if random.random() < 0.28: spawn_smoke(pile, intensity)
        pile.gas_emit_timer += dt
        if pile.gas_emit_timer > 0.18:
            pile.gas_emit_timer = 0
            color = (100,100,110)
            if pile.burning_single:
                comp = COMP_BY_ID.get(pile.burning_single)
                if comp:
                    cc = comp["color"]
                    color = (min(255,cc[0]//2+80), min(255,cc[1]//2+80), min(255,cc[2]//2+80))
            spawn_gas(pile.rect.centerx + random.uniform(-40,40), pile.rect.centery - 25, color, 0.8)

    for f in pile.flames[:]:
        f["life"] += dt
        f["x"] += f["vx"]*dt; f["y"] += f["vy"]*dt
        f["vy"] *= 0.97
        if f["life"] >= f["max_life"]: pile.flames.remove(f)

    for sp in pile.sparks[:]:
        sp["life"] += dt
        sp["x"] += sp["vx"]*dt; sp["y"] += sp["vy"]*dt
        sp["vy"] += 320*dt
        sp["vx"] *= 0.98
        if sp["life"] >= sp["max_life"]: pile.sparks.remove(sp)

    for sm in pile.smoke[:]:
        sm["life"] += dt
        sm["x"] += sm["vx"]*dt; sm["y"] += sm["vy"]*dt
        sm["size"] += 10*dt
        if sm["life"] >= sm["max_life"]: pile.smoke.remove(sm)

def update_gases(dt):
    for g in S.gases[:]:
        g.life += dt
        g.x += g.vx * dt
        g.y += g.vy * dt
        g.radius += 12 * dt
        g.amount *= (1 - 0.15*dt)
        if g.life >= g.max_life or g.amount < 0.05:
            S.gases.remove(g)

def draw_gradient_bg(surf):
    for y in range(VH):
        t = y/VH
        r = int(BG_TOP[0]*(1-t)+BG_BOT[0]*t)
        g = int(BG_TOP[1]*(1-t)+BG_BOT[1]*t)
        b = int(BG_TOP[2]*(1-t)+BG_BOT[2]*t)
        pygame.draw.line(surf,(r,g,b),(0,y),(VW,y))

def draw_panel(surf, rect, color=PANEL_BG, border=PANEL_BORDER, radius=8):
    pygame.draw.rect(surf, color, rect, border_radius=radius)
    pygame.draw.rect(surf, border, rect, width=1, border_radius=radius)

def draw_left_panel(surf):
    draw_panel(surf, LEFT_PANEL)
    title = font_md.render("компоненты", True, ACCENT)
    surf.blit(title, (LEFT_PANEL.x+12, LEFT_PANEL.y+12))
    cnt = font_xs.render(f"({len(COMPONENTS)} шт.) лкм — добавить", True, TEXT_DIM)
    surf.blit(cnt, (LEFT_PANEL.x+130, LEFT_PANEL.y+18))

    clip = pygame.Rect(LEFT_PANEL.x, LEFT_PANEL.y+38, LEFT_PANEL.width, LEFT_PANEL.height-46)
    old = surf.get_clip(); surf.set_clip(clip)
    vmx, vmy = to_virtual(pygame.mouse.get_pos())

    for i in range(VISIBLE_ITEMS+1):
        idx = i + S.scroll_offset
        if idx >= len(COMPONENTS): break
        c = COMPONENTS[idx]
        y = LEFT_PANEL.y + 42 + i*ITEM_HEIGHT
        r = pygame.Rect(LEFT_PANEL.x+6, y, LEFT_PANEL.width-12, ITEM_HEIGHT-2)
        hover = r.collidepoint((vmx,vmy))
        bg = (60,65,75) if hover else (45,48,55)
        pygame.draw.rect(surf, bg, r, border_radius=4)
        tc = {"oxidizer":(255,220,120),"fuel":(255,130,60),"salt":(180,130,255),
              "metal":(200,220,255),"catalyst":(120,200,120),"inhibitor":(100,160,255),
              "acid":(255,120,120),"base":(120,180,255)}.get(c["type"],(200,200,200))
        pygame.draw.circle(surf, tc, (r.x+12, r.centery), 5)
        pygame.draw.circle(surf, c["color"], (r.x+12, r.centery), 3)
        name_col = (255,220,140) if c.get("crafted") else TEXT
        name = font_xs.render(c["name"], True, name_col)
        surf.blit(name, (r.x+22, r.centery-7))
        m = component_mass(c)
        mt = font_xs.render(f"{m}г", True, TEXT_DIM)
        surf.blit(mt, (r.right-mt.get_width()-4, r.centery-7))
    surf.set_clip(old)

    if len(COMPONENTS) > VISIBLE_ITEMS:
        bar_x = LEFT_PANEL.right - 6
        bar_h = LEFT_PANEL.height - 46
        thumb_h = max(20, bar_h*VISIBLE_ITEMS/len(COMPONENTS))
        max_scroll = len(COMPONENTS)-VISIBLE_ITEMS
        thumb_y = LEFT_PANEL.y+42 + (bar_h-thumb_h)*(S.scroll_offset/max_scroll if max_scroll>0 else 0)
        pygame.draw.rect(surf,(70,75,85),(bar_x,LEFT_PANEL.y+42,3,bar_h),border_radius=2)
        pygame.draw.rect(surf,ACCENT,(bar_x,thumb_y,3,thumb_h),border_radius=2)

def draw_gases(surf):
    for g in S.gases:
        alpha = int(140 * g.amount * (1 - g.life/g.max_life))
        if alpha <= 0: continue
        r,gc,b = g.color
        rad = int(g.radius)
        if rad < 2: continue
        surf_g = pygame.Surface((rad*2, rad*2), pygame.SRCALPHA)
        for rr, a in [(rad, 0.25), (int(rad*0.7), 0.5), (int(rad*0.4), 0.9)]:
            if rr < 1: continue
            pygame.draw.circle(surf_g, (r,gc,b, int(alpha*a)), (rad, rad), rr)
        surf.blit(surf_g, (g.x-rad, g.y-rad), special_flags=pygame.BLEND_RGBA_ADD)

def draw_pile(surf, pile, active):
    r = pile.rect
    if r.width == 0: return
    if pile.temp > 60:
        glow = pygame.Surface((r.width+80, r.height+80), pygame.SRCALPHA)
        a = int(min(180, (pile.temp-60)*0.6))
        for rad in range(70, 0, -6):
            alpha = int(a*(1-rad/70)*0.4)
            pygame.draw.circle(glow, (255,120,50,alpha), (glow.get_width()//2, glow.get_height()//2), rad)
        surf.blit(glow, (r.x-40, r.y-40))

    if pile.ignited:
        glow = pygame.Surface((r.width+70, r.height+70), pygame.SRCALPHA)
        a = int(pile.glow_alpha)
        for rad in range(60, 0, -5):
            alpha = int(a*(1-rad/60)*0.35)
            pygame.draw.circle(glow, (255,150,50,alpha), (glow.get_width()//2, glow.get_height()//2), rad)
        surf.blit(glow, (r.x-35, r.y-35))

    pygame.draw.rect(surf, DROP_BG, r, border_radius=8)
    border_col = ACCENT if active else DROP_BORDER
    if pile.ignited: border_col = (255,120,60)
    if pile.exploded: border_col = (255,60,60)
    pygame.draw.rect(surf, border_col, r, width=2 if active else 1, border_radius=8)

    num = font_xs.render(f"#{pile.slot+1}", True, TEXT_DIM)
    surf.blit(num, (r.x+8, r.y+6))
    if pile.temp > 40:
        tc = (255,150,80) if pile.temp < 300 else (255,80,40)
        t = font_xs.render(f"{int(pile.temp)}°C", True, tc)
        surf.blit(t, (r.right-t.get_width()-8, r.y+6))

    if not pile.mixture:
        if active:
            h1 = font_xs.render("лкм по компоненту слева — добавить", True, TEXT_DIM)
            h2 = font_xs.render("пкм по слоту — очистить", True, TEXT_DIM)
            surf.blit(h1, (r.centerx-h1.get_width()//2, r.centery-14))
            surf.blit(h2, (r.centerx-h2.get_width()//2, r.centery+4))
        return

    chip_x = r.x + 8
    chip_y = r.y + 24
    max_w = r.width - 16
    for c in pile.mixture:
        label = c["name"].split("(")[0].strip()[:14]
        text = font_xs.render(label, True, TEXT)
        chip_w = text.get_width() + 22
        chip_h = 18
        if chip_x + chip_w > r.x + max_w:
            chip_x = r.x + 8; chip_y += chip_h + 3
        chip_rect = pygame.Rect(chip_x, chip_y, chip_w, chip_h)
        bg_chip = (60,65,75)
        if pile.burning_single == c["id"]: bg_chip = (120,60,40)
        if c.get("crafted"): bg_chip = (80,60,30)
        pygame.draw.rect(surf, bg_chip, chip_rect, border_radius=4)
        pygame.draw.circle(surf, c["color"], (chip_rect.x+8, chip_rect.centery), 3)
        surf.blit(text, (chip_rect.x+15, chip_rect.centery-text.get_height()//2))
        chip_x += chip_w + 3

    if pile.status:
        st = font_xs.render(pile.status, True, ACCENT)
        surf.blit(st, (r.centerx-st.get_width()//2, r.bottom-18))

    for sm in pile.smoke:
        t = sm["life"]/sm["max_life"]
        alpha = int(sm["alpha"]*(1-t))
        if alpha<=0: continue
        s = pygame.Surface((sm["size"]*2, sm["size"]*2), pygame.SRCALPHA)
        pygame.draw.circle(s, (100,105,115,alpha), (sm["size"],sm["size"]), int(sm["size"]))
        surf.blit(s, (sm["x"]-sm["size"], sm["y"]-sm["size"]), special_flags=pygame.BLEND_RGBA_ADD)

    for f in pile.flames:
        t = f["life"]/f["max_life"]
        alpha = int(255*(1-t)*0.65)
        if alpha<=0: continue
        r_,g_,b_ = f["color"]
        s = pygame.Surface((f["size"]*2, f["size"]*2), pygame.SRCALPHA)
        for rad, mul in [(f["size"],0.3),(int(f["size"]*0.65),0.6),(int(f["size"]*0.35),1.0)]:
            a = int(alpha*mul)
            if rad < 1: continue
            pygame.draw.circle(s, (r_,g_,b_,a), (f["size"],f["size"]), rad)
        surf.blit(s, (f["x"]-f["size"], f["y"]-f["size"]), special_flags=pygame.BLEND_RGBA_ADD)

    for sp in pile.sparks:
        t = sp["life"]/sp["max_life"]
        alpha = int(255*(1-t))
        if alpha<=0: continue
        r_,g_,b_ = sp["color"]
        s = pygame.Surface((sp["size"]*4, sp["size"]*4), pygame.SRCALPHA)
        pygame.draw.circle(s, (r_,g_,b_,alpha), (sp["size"]*2,sp["size"]*2), sp["size"])
        pygame.draw.circle(s, (255,255,255,alpha//2), (sp["size"]*2,sp["size"]*2), max(1,sp["size"]//2))
        surf.blit(s, (sp["x"]-sp["size"]*2, sp["y"]-sp["size"]*2), special_flags=pygame.BLEND_RGBA_ADD)

def draw_buttons(surf):
    vmx, vmy = to_virtual(pygame.mouse.get_pos())
    cur = S.current

    can_mix = len(cur.mixture) >= 2 and not cur.mixed and not cur.ignited
    col = (70,130,200) if can_mix else (50,55,65)
    if can_mix and BTN_MIX.collidepoint((vmx,vmy)): col = (90,150,220)
    pygame.draw.rect(surf, col, BTN_MIX, border_radius=6)
    t = font_md.render("смешать", True, TEXT if can_mix else TEXT_DIM)
    surf.blit(t, (BTN_MIX.centerx-t.get_width()//2, BTN_MIX.centery-t.get_height()//2))

    if cur.mixed and not cur.ignited:
        pulse = 0.5+0.5*math.sin(pygame.time.get_ticks()*0.006)
        base = (220,80,40)
        c2 = tuple(int(c*(0.7+0.3*pulse)) for c in base)
        if BTN_IGNITE.collidepoint((vmx,vmy)):
            c2 = tuple(min(255,int(c*1.2)) for c in c2)
        pygame.draw.rect(surf, c2, BTN_IGNITE, border_radius=6)
        t = font_md.render("поджечь", True, (255,255,255))
        surf.blit(t, (BTN_IGNITE.centerx-t.get_width()//2, BTN_IGNITE.centery-t.get_height()//2))
    else:
        pygame.draw.rect(surf, (45,50,60), BTN_IGNITE, border_radius=6)
        t = font_md.render("поджечь", True, TEXT_DIM)
        surf.blit(t, (BTN_IGNITE.centerx-t.get_width()//2, BTN_IGNITE.centery-t.get_height()//2))

    ready = [p for p in S.piles if p.mixed and not p.ignited and p.slot < S.visible_slots]
    col_all = (200,100,50) if ready else (50,55,65)
    if ready and BTN_IGNITE_ALL.collidepoint((vmx,vmy)): col_all = (230,130,70)
    pygame.draw.rect(surf, col_all, BTN_IGNITE_ALL, border_radius=6)
    t = font_md.render("поджечь всё", True, TEXT if ready else TEXT_DIM)
    surf.blit(t, (BTN_IGNITE_ALL.centerx-t.get_width()//2, BTN_IGNITE_ALL.centery-t.get_height()//2))

    col = (60,65,75) if not BTN_RESET.collidepoint((vmx,vmy)) else (85,90,105)
    pygame.draw.rect(surf, col, BTN_RESET, border_radius=6)
    t = font_md.render("сброс", True, TEXT)
    surf.blit(t, (BTN_RESET.centerx-t.get_width()//2, BTN_RESET.centery-t.get_height()//2))

    if S.visible_slots < MAX_PILES:
        col = (60,120,60) if not BTN_ADD_SLOT.collidepoint((vmx,vmy)) else (80,160,80)
        pygame.draw.rect(surf, col, BTN_ADD_SLOT, border_radius=6)
        t = font_md.render("+ слот", True, TEXT)
        surf.blit(t, (BTN_ADD_SLOT.centerx-t.get_width()//2, BTN_ADD_SLOT.centery-t.get_height()//2))
    else:
        pygame.draw.rect(surf, (40,45,50), BTN_ADD_SLOT, border_radius=6)
        t = font_md.render("макс. слотов", True, TEXT_DIM)
        surf.blit(t, (BTN_ADD_SLOT.centerx-t.get_width()//2, BTN_ADD_SLOT.centery-t.get_height()//2))

def draw_compat_bar(surf, rect, score):
    pygame.draw.rect(surf, (45,48,55), rect, border_radius=4)
    if score >= 7: col = GOOD
    elif score >= 4: col = MID
    else: col = BAD
    fill_w = int(rect.width * (score-1)/9)
    if fill_w>0:
        pygame.draw.rect(surf, col, (rect.x, rect.y, fill_w, rect.height), border_radius=4)
    pygame.draw.rect(surf, (90,95,105), rect, width=1, border_radius=4)
    for i in range(1,10):
        x = rect.x + rect.width*i/10
        pygame.draw.line(surf, (70,75,85), (x, rect.y+2), (x, rect.bottom-2), 1)
    label = font_xs.render(f"{score:.1f}/10", True, (255,255,255))
    surf.blit(label, (rect.centerx-label.get_width()//2, rect.centery-label.get_height()//2))

RECIPES_PANEL = pygame.Rect(RIGHT_PANEL.x, RIGHT_PANEL.y + RIGHT_PANEL.height - 170, RIGHT_PANEL.width, 160)
RECIPES = [
    ("чёрный порох",  ["KNO3","sulfur","charcoal"]),
    ("карамель",      ["KNO3","sugar"]),
    ("термит",        ["Fe2O3","Al"]),
    ("алюмотермит",   ["CuO","Al"]),
    ("ракетное топл.",["KClO4","Al"]),
    ("самовоспл.",    ["KMnO4","glyc"]),
]

def draw_recipes_panel(surf):
    draw_panel(surf, RECIPES_PANEL, color=(45,48,55))
    title = font_md.render("рецепты", True, ACCENT)
    surf.blit(title, (RECIPES_PANEL.x+12, RECIPES_PANEL.y+6))
    btn_w = (RECIPES_PANEL.width - 24) // 2
    btn_h = 26
    vmx, vmy = to_virtual(pygame.mouse.get_pos())
    for i, (name, ids) in enumerate(RECIPES):
        col = i % 2; row = i // 2
        x = RECIPES_PANEL.x + 10 + col*(btn_w+4)
        y = RECIPES_PANEL.y + 30 + row*(btn_h+4)
        r = pygame.Rect(x, y, btn_w, btn_h)
        hov = r.collidepoint((vmx,vmy))
        pygame.draw.rect(surf, (65,70,80) if hov else (55,60,70), r, border_radius=4)
        pygame.draw.rect(surf, (90,95,105), r, width=1, border_radius=4)
        t = font_xs.render(name, True, TEXT)
        surf.blit(t, (r.centerx-t.get_width()//2, r.centery-t.get_height()//2))

def check_recipe_click(pos):
    btn_w = (RECIPES_PANEL.width - 24) // 2
    btn_h = 26
    for i, (name, ids) in enumerate(RECIPES):
        col = i % 2; row = i // 2
        x = RECIPES_PANEL.x + 10 + col*(btn_w+4)
        y = RECIPES_PANEL.y + 30 + row*(btn_h+4)
        r = pygame.Rect(x, y, btn_w, btn_h)
        if r.collidepoint(pos):
            cur = S.current
            if cur.ignited: return True
            cur.mixture = [COMP_BY_ID[id_] for id_ in ids if id_ in COMP_BY_ID]
            new_mix, crafted_name, desc = try_craft(cur.mixture)
            if new_mix:
                cur.mixture = new_mix
            cur.mixed = True
            compat, msgs, _ = compute_compatibility(cur.mixture)
            cur.compat = compat
            cur.messages = msgs
            cur.status = f"рецепт: {name}"
            return True
    return False

BTN_SAVE = pygame.Rect(RIGHT_PANEL.x + 12, RIGHT_PANEL.y + RIGHT_PANEL.height - 230, 90, 22)
BTN_LOAD = pygame.Rect(RIGHT_PANEL.x + 110, RIGHT_PANEL.y + RIGHT_PANEL.height - 230, 90, 22)

def draw_right_panel(surf):
    draw_panel(surf, RIGHT_PANEL)
    analysis_rect = pygame.Rect(RIGHT_PANEL.x, RIGHT_PANEL.y, RIGHT_PANEL.width, RIGHT_PANEL.height - 240)
    title = font_md.render(f"анализ слота #{S.active_pile+1}", True, ACCENT)
    surf.blit(title, (analysis_rect.x+12, analysis_rect.y+12))

    cur = S.current
    y = analysis_rect.y + 42

    if not cur.mixture and not cur.burning_single:
        hint = font_sm.render("добавьте компоненты", True, TEXT_DIM)
        surf.blit(hint, (analysis_rect.x+12, y))
        for i, h in enumerate([
            "лкм по компоненту слева — добавить",
            "лкм по чипу — поджечь одиночно",
            "пкм по чипу — удалить чип",
            "пкм по слоту — очистить слот",
        ]):
            surf.blit(font_xs.render(h, True, TEXT_DIM), (analysis_rect.x+12, y+22+i*16))
    else:
        if cur.burning_single:
            det = analyze_mixture([COMP_BY_ID[cur.burning_single]], cur.burning_single, cur.temp)
        else:
            det = analyze_mixture(cur.mixture, temp=cur.temp)

        if det:
            compat, messages, _ = compute_compatibility(cur.mixture) if cur.mixture else (10.0,[],1.0)
            lbl = font_xs.render("совместимость", True, TEXT_DIM)
            surf.blit(lbl, (analysis_rect.x+12, y))
            y += 16
            draw_compat_bar(surf, pygame.Rect(analysis_rect.x+12, y, analysis_rect.width-24, 18), compat)
            y += 26

            power = det["power"]
            pt = font_xl.render(f"{power:.1f}", True, (255,200,100))
            surf.blit(pt, (analysis_rect.x+12, y))
            lbl = font_xs.render("мощность/100", True, TEXT_DIM)
            surf.blit(lbl, (analysis_rect.x+12+pt.get_width()+8, y+14))
            y += 30
            bar = pygame.Rect(analysis_rect.x+12, y, analysis_rect.width-24, 10)
            pygame.draw.rect(surf, (50,55,65), bar, border_radius=5)
            fw = int(bar.width*power/100)
            if fw>0:
                r_ = 255; g_ = int(200-150*power/100); b_ = int(50-40*power/100)
                pygame.draw.rect(surf, (r_,g_,b_), (bar.x, bar.y, fw, bar.height), border_radius=5)
            y += 18

            if det.get("wet_block"):
                wt = font_xs.render("⚠ мокрое — не горит", True, (255,120,90))
                surf.blit(wt, (analysis_rect.x+12, y))
                y += 16

            lines = [
                ("кислород", f"{det['oxygen']:.1f}"),
                ("энергия", f"{det['fuel_energy']:.1f}"),
                ("баланс", f"{det['balance']*100:.0f}%"),
                ("катализатор", f"{det['catalyst']:.1f}"),
                ("ингибитор", f"{det['inhibitor']:.1f}"),
                ("скорость", f"x{det['burn_rate']:.2f}"),
                ("длительность", f"{det['duration']:.1f}с"),
                ("температура", f"{int(cur.temp)}°C"),
                ("масса воды", f"{det['water_mass']:.0f}г"),
                ("масса топл.", f"{det['fuel_mass']:.0f}г"),
            ]
            for name,val in lines:
                surf.blit(font_xs.render(name, True, TEXT_DIM), (analysis_rect.x+12, y))
                v = font_xs.render(val, True, TEXT)
                surf.blit(v, (analysis_rect.right-12-v.get_width(), y))
                y += 16

            if messages:
                y += 2
                surf.blit(font_xs.render("реакции:", True, ACCENT), (analysis_rect.x+12, y))
                y += 14
                for m in messages[:3]:
                    surf.blit(font_xs.render("• "+m[:36], True, TEXT), (analysis_rect.x+14, y))
                    y += 13

    draw_recipes_panel(surf)

    vmx, vmy = to_virtual(pygame.mouse.get_pos())
    for btn, label in [(BTN_SAVE,"сохранить"),(BTN_LOAD,"загрузить")]:
        col = (65,70,80) if btn.collidepoint((vmx,vmy)) else (50,55,65)
        pygame.draw.rect(surf, col, btn, border_radius=4)
        t = font_xs.render(label, True, TEXT)
        surf.blit(t, (btn.centerx-t.get_width()//2, btn.centery-t.get_height()//2))

    stat_y = RIGHT_PANEL.bottom - 40
    s1 = font_xs.render(f"max мощность: {S.max_power:.0f}", True, (255,200,100))
    surf.blit(s1, (RIGHT_PANEL.x+12, stat_y-14))
    s2 = font_xs.render(f"взрывов: {S.explosions}", True, (255,140,100))
    surf.blit(s2, (RIGHT_PANEL.x+12, stat_y))
    if S.achievements:
        ach = "★"*min(len(S.achievements), 8)
        a = font_xs.render(ach, True, (255,220,100))
        surf.blit(a, (RIGHT_PANEL.right-a.get_width()-12, stat_y))

def draw_header(surf):
    t = font_xl.render("PyroLab", True, ACCENT)
    surf.blit(t, (VW//2-t.get_width()//2, 18))
    s = font_sm.render("массы • газы • автовоспламенение • крафт • рецепты", True, TEXT_DIM)
    surf.blit(s, (VW//2-s.get_width()//2, 50))
    hint = font_xs.render("лкм по списку — добавить • лкм по чипу — поджечь • пкм по чипу — удалить", True, (180,140,90))
    surf.blit(hint, (VW//2-hint.get_width()//2, 68))

def ignite_pile(pile, single_id=None):
    if single_id:
        comp = COMP_BY_ID.get(single_id)
        if not comp: return False
        if comp.get("ignite", 0) < 0.15 and comp["type"] not in ("fuel","metal"):
            pile.status = "не горит"
            return False
        if comp["type"] == "metal" and not metal_active(comp, pile.temp):
            pile.status = "металл не прогрет"
            return False
        det = analyze_mixture([comp], single_id, pile.temp)
        pile.burning_single = single_id
        pile.messages_colors = [comp["flame"]]
    else:
        if not pile.mixed: return False
        det = analyze_mixture(pile.mixture, temp=pile.temp)
        pile.burning_single = None
        compat, _, _ = compute_compatibility(pile.mixture)
        det["power"] *= (0.5 + 0.5*compat/10)
        pile.messages_colors = det["flame_colors"]

    if not det or det["power"] < 0.5:
        pile.status = "не загорится"
        return False
    if det.get("wet_block"):
        pile.status = "мокрое — не горит"
        return False
    if det.get("fuel_count", 0) == 0:
        pile.status = "нет топлива"
        return False

    is_explosion = det["power"] > 80 and det["burn_rate"] > 2.5
    if is_explosion:
        pile.exploded = True
        S.explosions += 1
        S.shake = 1.0
        S.flash_alpha = 255
        for _ in range(80):
            spawn_sparks(pile, 1.5, pile.messages_colors, big=True)
        for _ in range(12):
            spawn_gas(pile.rect.centerx, pile.rect.centery, (200,200,200), 1.5)
        pile.status = "ВЗРЫВ!"
        pile.max_burn_time = det["duration"] * 0.3
        S.achievements.add("Взрыв!")
    else:
        pile.status = f"горит ({det['power']:.0f})"

    pile.ignited = True
    pile.power = det["power"]
    pile.burn_time = 0
    pile.heat_elapsed = 0.0
    if not is_explosion:
        pile.max_burn_time = det["duration"] * (0.5 if single_id else 1.0)
    if pile.max_burn_time < 1.0: pile.max_burn_time = 1.0

    if det["power"] > S.max_power:
        S.max_power = det["power"]

    ids = set(c["id"] for c in (pile.mixture if not single_id else [COMP_BY_ID[single_id]]))
    if "thermite" in ids or ("Fe2O3" in ids and "Al" in ids):
        S.achievements.add("Термит")
    if "black_powder" in ids or {"KNO3","sulfur","charcoal"}.issubset(ids):
        S.achievements.add("Чёрный порох")
    if "KMnO4" in ids and "glyc" in ids:
        S.achievements.add("Самовоспламенение")
    return True

SAVE_FILE = "pyro_save.json"

def save_mixture(pile, path=SAVE_FILE):
    data = {"mixture":[c["id"] for c in pile.mixture], "mixed":pile.mixed, "compat":pile.compat}
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        pile.status = "сохранено"
    except Exception:
        pile.status = "ошибка"

def load_mixture(pile, path=SAVE_FILE):
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        pile.mixture = [COMP_BY_ID[i] for i in data.get("mixture",[]) if i in COMP_BY_ID]
        pile.mixed = data.get("mixed", False)
        compat, msgs, _ = compute_compatibility(pile.mixture)
        pile.compat = compat; pile.messages = msgs
        pile.status = "загружено"
    except Exception:
        pile.status = "нет сохранения"

running = True
last_time = pygame.time.get_ticks()/1000.0

while running:
    now = pygame.time.get_ticks()/1000.0
    dt = min(now-last_time, 0.05)
    last_time = now

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type in (pygame.MOUSEBUTTONDOWN, pygame.MOUSEBUTTONUP):
            vpos = to_virtual(event.pos)
            vmx, vmy = vpos
        else:
            vpos = to_virtual(pygame.mouse.get_pos())
            vmx, vmy = vpos

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if BTN_SAVE.collidepoint((vmx,vmy)): save_mixture(S.current); continue
                if BTN_LOAD.collidepoint((vmx,vmy)): load_mixture(S.current); continue
                if check_recipe_click(vpos): continue

                if BTN_ADD_SLOT.collidepoint((vmx,vmy)):
                    if S.visible_slots < MAX_PILES:
                        S.visible_slots += 1
                        update_slot_rects()
                    continue

                if BTN_MIX.collidepoint((vmx,vmy)):
                    cur = S.current
                    if len(cur.mixture) >= 2 and not cur.mixed and not cur.ignited:
                        new_mix, crafted_name, desc = try_craft(cur.mixture)
                        if new_mix:
                            cur.mixture = new_mix
                            cur.status = f"⚗ {crafted_name}"
                            if check_auto_ignite(cur):
                                ignite_pile(cur)
                        else:
                            cur.mixed = True
                            compat, msgs, _ = compute_compatibility(cur.mixture)
                            cur.compat = compat
                            cur.messages = msgs
                            cur.status = f"смешано ({compat:.1f}/10)"
                            if check_auto_ignite(cur):
                                ignite_pile(cur)
                    continue

                if BTN_IGNITE.collidepoint((vmx,vmy)):
                    cur = S.current
                    if cur.mixed and not cur.ignited:
                        ignite_pile(cur)
                    continue

                if BTN_IGNITE_ALL.collidepoint((vmx,vmy)):
                    for p in S.piles:
                        if p.mixed and not p.ignited and p.slot < S.visible_slots:
                            ignite_pile(p)
                    continue

                if BTN_RESET.collidepoint((vmx,vmy)):
                    for p in S.piles: p.reset()
                    S.shake = 0
                    S.gases.clear()
                    continue

                c = get_component_at(vpos)
                if c:
                    cur = S.current
                    if not cur.ignited:
                        cur.mixture.append(c)
                        cur.mixed = False
                        if check_auto_ignite(cur):
                            ignite_pile(cur)
                        else:
                            cur.status = f"+{c['name'].split()[0]}"
                    continue
                pile = get_pile_at(vpos)
                if pile:
                    S.active_pile = pile.slot
                    if pile.mixture and not pile.ignited:
                        ci = get_chip_at(pile, vpos)
                        if ci is not None:
                            ignite_pile(pile, pile.mixture[ci]["id"])
                            continue

            elif event.button == 3:
                pile = get_pile_at(vpos)
                if pile:
                    S.active_pile = pile.slot
                    if pile.mixture and not pile.ignited:
                        ci = get_chip_at(pile, vpos)
                        if ci is not None:
                            pile.mixture.pop(ci)
                            pile.mixed = False
                            pile.status = "чип удалён"
                        else:
                            pile.reset()
                    else:
                        pile.reset()

        elif event.type == pygame.MOUSEWHEEL:
            if LEFT_PANEL.collidepoint((vmx,vmy)):
                S.scroll_offset = max(0, min(len(COMPONENTS)-VISIBLE_ITEMS, S.scroll_offset - event.y))

    for pile in S.piles:
        if pile.slot >= S.visible_slots: continue
        if pile.ignited:
            pile.burn_time += dt
            pile.heat_elapsed += dt
            intensity = pile.power/100.0
            remaining = pile.max_burn_time - pile.burn_time
            if remaining < 1.0:
                intensity *= max(0.0, remaining)
            pile.glow_alpha = min(180, pile.glow_alpha+400*dt) if remaining>0.3 else max(0, pile.glow_alpha-250*dt)
            update_particles(pile, dt, intensity)

            t_norm, t_max, h_time = get_temp_profile(pile)
            if pile.heat_elapsed < h_time:
                k = pile.heat_elapsed / max(h_time, 0.01)
                target = 20.0 + (t_norm - 20.0) * (1.0 - (1.0 - k)**2)
            else:
                k = min(1.0, (pile.heat_elapsed - h_time) / max(3.0 * h_time, 0.01))
                target = t_norm + (t_max - t_norm) * k
            pile.temp += (target - pile.temp) * min(1.0, 4.0 * dt)
            pile.temp = min(pile.temp, t_max)

            if pile.burn_time >= pile.max_burn_time:
                pile.ignited = False
                pile.status = "погасло"
                pile.burning_single = None
                pile.exploded = False
                pile.heat_elapsed = 0.0
        else:
            pile.glow_alpha = max(0, pile.glow_alpha - 300*dt)
            update_particles(pile, dt, 0)
            if pile.temp > 20:
                pile.temp = max(20, pile.temp - 30*dt)

        if pile.ignited and pile.mixture and len(pile.mixture) > 1:
            for c in pile.mixture:
                if pile.burning_single != c["id"]:
                    if pile.temp > c.get("temp_ignite", 9999):
                        pile.burning_single = c["id"]
                        pile.messages_colors = [c["flame"]]
                        break

    update_gases(dt)

    if S.shake > 0:
        S.shake = max(0, S.shake - 2.5*dt)
    if S.flash_alpha > 0:
        S.flash_alpha = max(0, S.flash_alpha - 600*dt)

    shake_dx = random.uniform(-1,1) * S.shake * 14
    shake_dy = random.uniform(-1,1) * S.shake * 14

    canvas.fill((0,0,0))
    draw_gradient_bg(canvas)
    draw_header(canvas)
    draw_left_panel(canvas)
    draw_gases(canvas)
    for p in S.piles:
        draw_pile(canvas, p, active=(p.slot == S.active_pile))
    draw_buttons(canvas)
    draw_right_panel(canvas)

    if S.flash_alpha > 0:
        flash = pygame.Surface((VW, VH), pygame.SRCALPHA)
        flash.fill((255, 220, 180, int(S.flash_alpha)))
        canvas.blit(flash, (0,0), special_flags=pygame.BLEND_RGBA_ADD)

    win_w, win_h = screen.get_size()
    scale = min(win_w / VW, win_h / VH)
    off_x = (win_w - VW * scale) / 2
    off_y = (win_h - VH * scale) / 2

    screen.fill((0,0,0))
    scaled_canvas = pygame.transform.scale(canvas, (int(VW * scale), int(VH * scale)))
    screen.blit(scaled_canvas, (off_x + shake_dx, off_y + shake_dy))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()




#TODO:
#рефакторинг кода
#убрать старые функции
#поработать над UI
#моды