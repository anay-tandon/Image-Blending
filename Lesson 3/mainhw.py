import cv2

pikachu = cv2.imread('pikachu.png')
ash = cv2.imread('ash.png')

pika_resized = cv2.resize(pikachu, (400, 400))
ash_resized = cv2.resize(ash, (400, 400))

blended = cv2.subtract(pika_resized, ash_resized)
cv2.imshow('Blended Image', blended)

cv2.waitKey(0)
cv2.destroyAllWindows()