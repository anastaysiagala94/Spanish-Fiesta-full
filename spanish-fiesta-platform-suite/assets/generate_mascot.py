from PIL import Image, ImageDraw
img = Image.new("RGBA", (200,200), (255,255,255,0))
d = ImageDraw.Draw(img)
d.ellipse([40,40,160,160], fill="#43A047", outline="#2E7D32", width=6)
d.rectangle([100,20,140,40], fill="#FDD835", outline="#E53935", width=4) # sombrero
d.ellipse([120,70,135,85], fill="#FFF") # eye
d.ellipse([126,78,131,82], fill="#E53935") # pupil
d.rectangle([70,120,130,135], fill="#E53935") # flashcard
img.save("parrot_mascot.png")