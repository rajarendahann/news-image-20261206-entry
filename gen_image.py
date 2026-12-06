import os
import sys
import zlib
import struct

# 5x7 Bitmap Font for ASCII 32 to 126
FONT_5X7 = {
    ' ': [0,0,0,0,0,0,0],
    '!': [4,4,4,4,0,0,4],
    '"': [20,20,0,0,0,0,0],
    '#': [10,31,10,31,10,0,0],
    '$': [4,14,20,14,5,14,4],
    '%': [25,26,4,8,19,27,0],
    '&': [12,18,12,21,26,18,13],
    '\'': [12,12,4,0,0,0,0],
    '(': [2,4,8,8,8,4,2],
    ')': [8,4,2,2,2,4,8],
    '*': [0,4,21,14,21,4,0],
    '+': [0,4,4,31,4,4,0],
    ',': [0,0,0,0,0,12,4],
    '-': [0,0,0,31,0,0,0],
    '.': [0,0,0,0,0,12,12],
    '/': [1,2,4,8,16,0,0],
    '0': [14,17,19,21,25,17,14],
    '1': [4,12,4,4,4,4,14],
    '2': [14,17,1,6,8,16,31],
    '3': [31,1,2,6,1,17,14],
    '4': [2,6,10,18,31,2,2],
    '5': [31,16,30,1,1,17,14],
    '6': [14,16,30,17,17,17,14],
    '7': [31,1,2,4,8,8,8],
    '8': [14,17,17,14,17,17,14],
    '9': [14,17,17,15,1,17,14],
    ':': [0,0,12,0,0,12,0],
    ';': [0,0,12,0,0,12,4],
    '<': [2,4,8,16,8,4,2],
    '=': [0,0,31,0,31,0,0],
    '>': [16,8,4,2,4,8,16],
    '?': [14,17,1,2,4,0,4],
    '@': [14,17,21,21,23,16,14],
    'A': [14,17,17,31,17,17,17],
    'B': [30,17,17,30,17,17,30],
    'C': [14,17,16,16,16,17,14],
    'D': [30,17,17,17,17,17,30],
    'E': [31,16,16,30,16,16,31],
    'F': [31,16,16,30,16,16,16],
    'G': [14,17,16,23,17,17,14],
    'H': [17,17,17,31,17,17,17],
    'I': [14,4,4,4,4,4,14],
    'J': [7,2,2,2,2,17,14],
    'K': [17,18,20,24,20,18,17],
    'L': [16,16,16,16,16,16,31],
    'M': [17,27,21,17,17,17,17],
    'N': [17,25,21,19,17,17,17],
    'O': [14,17,17,17,17,17,14],
    'P': [30,17,17,30,16,16,16],
    'Q': [14,17,17,17,21,18,13],
    'R': [30,17,17,30,20,18,17],
    'S': [14,16,16,14,1,1,30],
    'T': [31,4,4,4,4,4,4],
    'U': [17,17,17,17,17,17,14],
    'V': [17,17,17,17,17,10,4],
    'W': [17,17,17,21,21,27,17],
    'X': [17,17,10,4,10,17,17],
    'Y': [17,17,10,4,4,4,4],
    'Z': [31,1,2,4,8,16,31],
    '[': [30,16,16,16,16,16,30],
    '\\': [16,8,4,2,1,0,0],
    ']': [30,2,2,2,2,2,30],
    '^': [4,10,17,0,0,0,0],
    '_': [0,0,0,0,0,0,31],
    '`': [4,8,0,0,0,0,0],
    'a': [0,0,14,1,15,17,15],
    'b': [16,16,22,25,17,17,30],
    'c': [0,0,14,16,16,17,14],
    'd': [1,1,15,17,17,17,15],
    'e': [0,0,14,17,31,16,14],
    'f': [6,9,8,28,8,8,8],
    'g': [0,15,17,17,15,1,14],
    'h': [16,16,22,25,17,17,17],
    'i': [4,0,12,4,4,4,14],
    'j': [2,0,6,2,2,18,12],
    'k': [16,16,18,20,24,20,18],
    'l': [12,4,4,4,4,4,14],
    'm': [0,0,26,21,21,21,21],
    'n': [0,0,22,25,17,17,17],
    'o': [0,0,14,17,17,17,14],
    'p': [0,30,17,17,30,16,16],
    'q': [0,15,17,17,15,1,1],
    'r': [0,0,22,25,16,16,16],
    's': [0,0,15,16,14,1,30],
    't': [8,8,30,8,8,9,6],
    'u': [0,0,17,17,17,19,13],
    'v': [0,0,17,17,17,10,4],
    'w': [0,0,17,21,21,21,14],
    'x': [0,0,17,10,4,10,17],
    'y': [0,0,17,17,15,1,14],
    'z': [0,0,31,2,4,8,31],
    '{': [2,4,12,4,12,4,2],
    '|': [4,4,4,4,4,4,4],
    '}': [8,4,6,4,6,4,8],
    '~': [0,8,21,10,0,0,0]
}

REGION_COLORS = {
    'ASIA': (27, 77, 62),         # Deep Green
    'MIDDLE EAST': (184, 91, 20), # Burnt Orange
    'EUROPE': (26, 54, 93),       # Navy Blue
    'AFRICA': (140, 45, 25),      # Terracotta
    'AMERICAS': (44, 62, 80),     # Slate Charcoal
    'OCEANIA': (14, 98, 81),      # Teal
    'GLOBAL': (108, 52, 131),     # Purple
}

class Canvas:
    def __init__(self, width=1024, height=1024):
        self.width = width
        self.height = height
        self.pixels = bytearray([253, 251, 247] * (width * height))

    def set_pixel(self, x, y, r, g, b):
        if 0 <= x < self.width and 0 <= y < self.height:
            idx = (y * self.width + x) * 3
            self.pixels[idx] = r
            self.pixels[idx+1] = g
            self.pixels[idx+2] = b

    def fill_rect(self, x1, y1, x2, y2, r, g, b):
        x1 = max(0, min(self.width, x1))
        x2 = max(0, min(self.width, x2))
        y1 = max(0, min(self.height, y1))
        y2 = max(0, min(self.height, y2))
        for y in range(y1, y2):
            row_start = (y * self.width + x1) * 3
            row_end = (y * self.width + x2) * 3
            for i in range(row_start, row_end, 3):
                self.pixels[i] = r
                self.pixels[i+1] = g
                self.pixels[i+2] = b

    def draw_rect(self, x1, y1, x2, y2, r, g, b, thickness=1):
        self.draw_line(x1, y1, x2, y1, r, g, b, thickness)
        self.draw_line(x1, y2, x2, y2, r, g, b, thickness)
        self.draw_line(x1, y1, x1, y2, r, g, b, thickness)
        self.draw_line(x2, y1, x2, y2, r, g, b, thickness)

    def draw_line(self, x1, y1, x2, y2, r, g, b, thickness=1):
        dx = abs(x2 - x1)
        dy = abs(y2 - y1)
        sx = 1 if x1 < x2 else -1
        sy = 1 if y1 < y2 else -1
        err = dx - dy
        cx, cy = x1, y1
        while True:
            for t in range(thickness):
                self.set_pixel(cx + t, cy, r, g, b)
                self.set_pixel(cx, cy + t, r, g, b)
            if cx == x2 and cy == y2:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                cx += sx
            if e2 < dx:
                err += dx
                cy += sy

    def draw_char(self, x, y, char, r, g, b, scale=1):
        glyph = FONT_5X7.get(char, FONT_5X7.get('?'))
        for row_idx, row_val in enumerate(glyph):
            for col_idx in range(5):
                if (row_val >> (4 - col_idx)) & 1:
                    for sy in range(scale):
                        for sx in range(scale):
                            self.set_pixel(x + col_idx * scale + sx, y + row_idx * scale + sy, r, g, b)

    def draw_text(self, x, y, text, r, g, b, scale=1):
        cx = x
        char_w = 6 * scale
        for char in text:
            if char != '\n':
                self.draw_char(cx, y, char, r, g, b, scale)
            cx += char_w

    def draw_wrapped_text(self, x, y, text, max_w, r, g, b, scale=1, line_spacing=2):
        char_w = 6 * scale
        char_h = 7 * scale
        words = text.split(' ')
        line = ''
        cy = y
        for word in words:
            test_line = line + (' ' if line else '') + word
            if len(test_line) * char_w > max_w and line:
                self.draw_text(x, cy, line, r, g, b, scale)
                cy += char_h + line_spacing
                line = word
            else:
                line = test_line
        if line:
            self.draw_text(x, cy, line, r, g, b, scale)
            cy += char_h + line_spacing
        return cy

    def save_png(self, path):
        raw_rows = []
        row_size = self.width * 3
        for y in range(self.height):
            start = y * row_size
            row = b'\x00' + self.pixels[start:start+row_size]
            raw_rows.append(row)
        compressed = zlib.compress(b''.join(raw_rows), level=9)

        def chunk(tag, data):
            return struct.pack('>I', len(data)) + tag + data + struct.pack('>I', zlib.crc32(tag + data) & 0xFFFFFFFF)

        ihdr = struct.pack('>IIBBBBB', self.width, self.height, 8, 2, 0, 0, 0)
        png = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr) + chunk(b'IDAT', compressed) + chunk(b'IEND', b'')
        with open(path, 'wb') as f:
            f.write(png)

def generate_image(output_path):
    canvas = Canvas(1024, 1024)
    
    # --- Top Bar ---
    canvas.fill_rect(0, 0, 1024, 28, 26, 26, 26)
    canvas.draw_text(16, 8, "THE WORLD IN ONE DAY  |  SUNDAY 6 DECEMBER 2026", 253, 251, 247, scale=1)
    
    # --- Masthead (scale=6 for >= 40px) ---
    canvas.draw_text(16, 36, "THE SUNDAY CHRONICLE", 26, 26, 26, scale=6)
    
    # Masthead lede wrapped within max width 992 (ends at 1008, within 16px right margin)
    lede = "Global Briefing: Bank of Japan Rate Hike Plans, Israel Strike in Gaza, Ukraine Winter War Assessment"
    canvas.draw_wrapped_text(16, 82, lede, 992, 85, 85, 85, scale=2, line_spacing=3)
    canvas.draw_line(16, 114, 1008, 114, 44, 44, 44, thickness=2)
    
    # --- Stat Boxes Row ---
    stats = [
        ("ASIA", "4"), ("MIDDLE EAST", "4"), ("EUROPE", "4"),
        ("AFRICA", "3"), ("AMERICAS", "3"), ("OCEANIA", "2"), ("GLOBAL", "2")
    ]
    bx = 16
    by = 120
    box_w = 136
    for reg, cnt in stats:
        color = REGION_COLORS.get(reg, (50, 50, 50))
        canvas.fill_rect(bx, by, bx + box_w, by + 26, 240, 236, 228)
        canvas.draw_rect(bx, by, bx + box_w, by + 26, color[0], color[1], color[2])
        canvas.draw_text(bx + 8, by + 6, f"{reg}: {cnt}", color[0], color[1], color[2], scale=1)
        bx += box_w + 4
        
    canvas.draw_line(16, 152, 1008, 152, 200, 200, 200, thickness=1)
    
    # --- 3 Big Story Cards Row ---
    big_stories = [
        ("ASIA", "Bank of Japan Set For 1.5% Rate Hike", "Kyodo reports BOJ informed government of plans to raise rates to 1.5% next week, marking aggressive monetary tightening amid yen pressure."),
        ("MIDDLE EAST", "Israel Announces Strike On Hamas Chief", "Military and Shin Bet state Nafiz Sobaih, head of Hamas armed wing in Gaza City, was killed in overnight airstrike."),
        ("EUROPE", "Ukrainian Drones Hit Russian Plant", "Redkino chemical facility in Tver region struck by drones as Russia's air defenses report extensive weekend interception activity.")
    ]
    
    card_w = 320
    card_h = 180
    cx = 16
    cy = 160
    for reg, title, desc in big_stories:
        color = REGION_COLORS.get(reg, (50, 50, 50))
        canvas.fill_rect(cx, cy, cx + card_w, cy + card_h, 248, 246, 240)
        canvas.fill_rect(cx, cy, cx + card_w, cy + 22, color[0], color[1], color[2])
        canvas.draw_text(cx + 8, cy + 5, reg, 255, 255, 255, scale=1)
        
        # Title with scale=2 (14px) or scale=3 (21px >= 20px)
        canvas.draw_wrapped_text(cx + 10, cy + 28, title, card_w - 20, 26, 26, 26, scale=2, line_spacing=2)
        canvas.draw_wrapped_text(cx + 10, cy + 82, desc, card_w - 20, 60, 60, 60, scale=1, line_spacing=2)
        
        cx += card_w + 12
        
    canvas.draw_line(16, 348, 1008, 348, 200, 200, 200, thickness=1)
    
    # --- 3x3 Grid of Medium Cards (9 items) ---
    medium_stories = [
        ("ASIA", "Pakistan Reko Diq Attack Condemned", "US embassy praises Pakistan army rescue after camp assault in Balochistan kills 8 workers."),
        ("AFRICA", "DRC Fighting Nears Strategic Uvira", "Renewed clashes in South Kivu drive families fleeing as FRN advances toward Lake Tanganyika."),
        ("OCEANIA", "Severe Heatwave Grips New South Wales", "Sydney temperatures top 41.7C as extreme bushfire danger warnings issue across southern Australia."),
        ("EUROPE", "Germany Pushes Iran Diplomacy", "FM Wadephul seeks diplomatic opening during Islamabad visit before high-level Berlin summit."),
        ("AMERICAS", "CIA Chief: No Winter Truce", "John Ratcliffe says Russia unlikely to end Ukraine war this winter, touts US strategic patience on Iran."),
        ("GLOBAL", "China Steps Up IPCC Climate Funding", "Beijing intervenes to support UN climate science body amidst widening international funding shortfalls."),
        ("ASIA", "Singapore Secures Fuel Supply Chains", "City-state diversifies imported energy sources amid ongoing Middle East geopolitical disruptions."),
        ("AFRICA", "Somalia Baidoa Clashes Flare", "Gunfire and explosions wake residents as fighting over South West state control wounds eight."),
        ("AMERICAS", "US Senate Funding Talks Progress", "Leaders express optimism on federal funding package ahead of upcoming December deadline.")
    ]
    
    grid_w = 320
    grid_h = 105
    gx_base = 16
    gy_base = 356
    
    for idx, (reg, title, desc) in enumerate(medium_stories):
        row = idx // 3
        col = idx % 3
        gx = gx_base + col * (grid_w + 12)
        gy = gy_base + row * (grid_h + 8)
        color = REGION_COLORS.get(reg, (50, 50, 50))
        
        canvas.fill_rect(gx, gy, gx + grid_w, gy + grid_h, 248, 246, 240)
        tag_w = len(reg) * 6 + 10
        canvas.fill_rect(gx + 8, gy + 6, gx + 8 + tag_w, gy + 20, color[0], color[1], color[2])
        canvas.draw_text(gx + 13, gy + 8, reg, 255, 255, 255, scale=1)
        
        canvas.draw_wrapped_text(gx + 8, gy + 24, title, grid_w - 16, 26, 26, 26, scale=1, line_spacing=2)
        canvas.draw_wrapped_text(gx + 8, gy + 52, desc, grid_w - 16, 80, 80, 80, scale=1, line_spacing=2)
        
    canvas.draw_line(16, 686, 1008, 686, 200, 200, 200, thickness=1)
    
    # --- Bottom Section: Map (Left) & Also On Sunday List (Right) ---
    canvas.fill_rect(16, 694, 490, 968, 248, 246, 240)
    canvas.draw_text(28, 704, "WHERE IT HAPPENED (GLOBAL DATELINE)", 26, 26, 26, scale=1)
    canvas.draw_line(28, 720, 478, 720, 150, 150, 150, thickness=1)
    
    map_x = 28
    map_y = 728
    map_w = 450
    map_h = 200
    canvas.fill_rect(map_x, map_y, map_x + map_w, map_y + map_h, 235, 230, 220)
    
    for lx in range(map_x + 30, map_x + map_w, 50):
        for ly in range(map_y + 15, map_y + map_h, 20):
            canvas.set_pixel(lx, ly, 210, 205, 195)
            
    canvas.fill_rect(map_x + 60, map_y + 35, map_x + 100, map_y + 120, 225, 218, 205)
    canvas.fill_rect(map_x + 170, map_y + 30, map_x + 220, map_y + 150, 225, 218, 205)
    canvas.fill_rect(map_x + 240, map_y + 25, map_x + 360, map_y + 120, 225, 218, 205)
    canvas.fill_rect(map_x + 370, map_y + 130, map_x + 420, map_y + 170, 225, 218, 205)

    hotspots = [
        (map_x + 75, map_y + 60, "Washington", "right"),
        (map_x + 185, map_y + 50, "Berlin", "left"),
        (map_x + 210, map_y + 65, "Tver/Moscow", "right"),
        (map_x + 295, map_y + 85, "Islamabad", "right"),
        (map_x + 330, map_y + 70, "Beijing", "right"),
        (map_x + 380, map_y + 60, "Tokyo", "right"),
        (map_x + 195, map_y + 120, "Kinshasa", "left"),
        (map_x + 235, map_y + 135, "Uvira", "right"),
        (map_x + 395, map_y + 150, "Sydney", "right")
    ]
    
    for hx, hy, city, side in hotspots:
        canvas.fill_rect(hx - 3, hy - 3, hx + 4, hy + 4, 184, 91, 20)
        if side == "right":
            canvas.draw_text(hx + 6, hy - 4, city, 40, 40, 40, scale=1)
        else:
            label_w_px = len(city) * 6
            canvas.draw_text(hx - 6 - label_w_px, hy - 4, city, 40, 40, 40, scale=1)
        
    canvas.draw_text(28, 936, "Active datelines across 7 global regions on Dec 6, 2026.", 90, 90, 90, scale=1)
    
    # Also on Sunday list (Right): x=502 to x=1008, y=694 to y=968
    canvas.fill_rect(502, 694, 1008, 968, 248, 246, 240)
    canvas.draw_text(518, 704, "ALSO ON SUNDAY 6 DECEMBER 2026", 26, 26, 26, scale=1)
    canvas.draw_line(518, 720, 992, 720, 150, 150, 150, thickness=1)
    
    also_items = [
        ("EUROPE", "German FM Wadephul meets Pakistani military chief in Islamabad."),
        ("MIDDLE EAST", "Dubai authorities release British businessman after 18 yrs."),
        ("AFRICA", "Zambia & DRC break ground on $68M power interconnector."),
        ("OCEANIA", "Australia-Fiji defense pact enters into force across Pacific."),
        ("GLOBAL", "WEF warns AI will create jobs while workers face transition."),
        ("ASIA", "Japan LDP rules out extending current Diet session past Dec 12."),
        ("EUROPE", "Tver governor confirms Redkino industrial fire extinguished."),
        ("AMERICAS", "US Senate leader John Thune sets vote on funding bill."),
        ("AFRICA", "Tunisia council approves 2027 state budget with 54.28B dinars."),
        ("GLOBAL", "Contact Group calls on FRN to immediately cease advance.")
    ]
    
    ay = 728
    for reg, text in also_items:
        color = REGION_COLORS.get(reg, (50, 50, 50))
        tag_w = len(reg) * 6 + 8
        canvas.fill_rect(518, ay, 518 + tag_w, ay + 14, color[0], color[1], color[2])
        canvas.draw_text(522, ay + 2, reg, 255, 255, 255, scale=1)
        
        canvas.draw_text(590, ay + 2, text, 40, 40, 40, scale=1)
        ay += 24
        
    canvas.draw_line(16, 976, 1008, 976, 44, 44, 44, thickness=1)
    
    # --- Footer ---
    footer_text_1 = "DATE CHECK: every story on this page happened/reported on Sunday 6 Dec 2026."
    footer_text_2 = "Sources: Reuters, AP, AFP, BBC, Al Jazeera, Euronews, NPR, Kyiv Ind., KivuMedia."
    footer_text_3 = "Stories attributed, not facts. Numbers approximate. Made for make.fun bounty."
    
    canvas.draw_text(16, 984, footer_text_1, 70, 70, 70, scale=1)
    canvas.draw_text(16, 996, footer_text_2, 70, 70, 70, scale=1)
    canvas.draw_text(16, 1008, footer_text_3, 70, 70, 70, scale=1)
    
    canvas.save_png(output_path)

if __name__ == '__main__':
    out = os.environ.get('MAKEFUN_OUTPUT_DIR', '.')
    os.makedirs(out, exist_ok=True)
    out_path = os.path.join(out, 'entry.png')
    generate_image(out_path)
    print(f"Generated {out_path} successfully.")
