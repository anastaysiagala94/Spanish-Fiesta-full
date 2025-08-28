from PIL import Image, ImageDraw
def create_logo():
    img = Image.new('RGB', (400, 400), color='red')
    d = ImageDraw.Draw(img)
    d.text((100, 180), "Spanish Fiesta", fill='yellow')
    img.save('fiesta_logo.png')
def create_banner():
    img = Image.new('RGB', (1200, 300), color='orange')
    d = ImageDraw.Draw(img)
    d.text((350, 120), "¡Bienvenidos a Spanish Fiesta!", fill='blue')
    img.save('fiesta_banner.jpg')
def create_mascot():
    img = Image.new('RGB', (200, 200), color='white')
    d = ImageDraw.Draw(img)
    d.ellipse([50,50,150,150], fill='green')
    d.text((70, 90), "SF", fill='red')
    img.save('mascot.png')
def create_video():
    with open('sample_video.mp4', 'wb') as f:
        f.write(b'SPANISH FIESTA SAMPLE VIDEO')
if __name__ == "__main__":
    create_logo()
    create_banner()
    create_mascot()
    create_video()