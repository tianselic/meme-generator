import base64
import io
import os
import socket

from flask import Flask, render_template, request
from PIL import Image, ImageDraw, ImageFont

app = Flask(__name__)


def wrap(draw, text, font, max_width):
    lines, line = [], ""
    for word in text.split():
        test = f"{line} {word}".strip()
        if draw.textlength(test, font=font) <= max_width or not line:
            line = test
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def make_meme(image, top, bottom):
    image = image.convert("RGB")
    draw = ImageDraw.Draw(image)
    w, h = image.size
    size = max(w // 12, 12)
    font = ImageFont.load_default(size=size)
    stroke = max(size // 15, 1)

    def draw_lines(lines, y):
        for line in lines:
            x = (w - draw.textlength(line, font=font)) / 2
            draw.text((x, y), line, font=font, fill="white",
                      stroke_width=stroke, stroke_fill="black")
            y += size * 1.2

    top_lines = wrap(draw, top.upper(), font, w * 0.95)
    bottom_lines = wrap(draw, bottom.upper(), font, w * 0.95)
    draw_lines(top_lines, h * 0.03)
    draw_lines(bottom_lines, h * 0.97 - len(bottom_lines) * size * 1.2)
    return image


@app.route("/", methods=["GET", "POST"])
def index():
    meme = None
    if request.method == "POST":
        # 1. prejem datoteke
        image = Image.open(request.files["image"].stream)
        # 2. obdelava
        result = make_meme(image, request.form.get("top", ""), request.form.get("bottom", ""))
        # 3. vrnitev slike
        buffer = io.BytesIO()
        result.save(buffer, format="PNG")
        meme = base64.b64encode(buffer.getvalue()).decode()
    return render_template("index.html", meme=meme, container=socket.gethostname())


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
