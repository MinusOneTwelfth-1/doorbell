# RGB565 color values; omit these if your project already defines them.
WHITE = 0xFFFF
GREEN = 0x07E0
GREY  = 0x8410

def fnBars(vals=(0.5, 0.2, 0.7, 0.6, 0.9),
           colors=(WHITE, GREEN, GREY, GREEN, WHITE),
           x=0, y=0, width=128, height=128):
    if len(vals) != len(colors):
        raise ValueError("vals and colors must have the same length")
    if width <= 0 or height <= 0:
        raise ValueError("width and height must be positive")

    count = len(vals)
    if count == 0:
        return

    baseline = y + height - 1
    for i, value in enumerate(vals):
        value = max(0.0, min(1.0, float(value)))
        px = x + ((2 * i + 1) * width) // (2 * count)
        bar_height = int(value * (height - 1))
        M5.Lcd.drawLine(px, baseline, px, baseline - bar_height, colors[i])
