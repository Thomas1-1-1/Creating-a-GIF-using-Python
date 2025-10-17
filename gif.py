import imageio.v3 as iio
filenames=['/Users/thomasedwar/Downloads/dino1.png','/Users/thomasedwar/Downloads/dino2.png','/Users/thomasedwar/Downloads/dino3.png','/Users/thomasedwar/Downloads/dino4.png']
images=[]
for filename in filenames:
  images.append(iio.imread(filename))
  
  
iio.imwrite('dinos.gif', images, duration = 500, loop = 0)

print("GIF created successfully.")
