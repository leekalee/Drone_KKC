import cv2

img = cv2.imread('/home/begimot/Документы/Drone_KKC/day03/img.png')
while True:
    cv2.imshow("Color Image",img)
    key = cv2.waitKey(0) & 0xff
    if key == 27 or key == ord('q'):
        break

cv2.destroyAllWindows()



# if key == ord("q"):
#     cv2.destroyAllWindows()
# elif key == ord('s'):
#     cv2.imwrite("Lena.png", img)
#     cv2.destroyAllWindows()
# else
#     print("jisjdis")