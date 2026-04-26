import cv2

pikachu = cv2.imread('pikachu.png')
ash = cv2.imread('ash.png')

pika_resized = cv2.resize(pikachu, (300, 300))
ash_resized = cv2.resize(ash, (300, 300))

blended = cv2.addWeighted(pika_resized, 0.2, ash_resized, 0.8, 10)
cv2.imshow('Blended Image', blended)

cv2.waitKey(0)
cv2.destroyAllWindows()
