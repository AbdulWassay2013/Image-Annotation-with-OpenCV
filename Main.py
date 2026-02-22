import cv2
import matplotlib.pyplot as plt

image_path = "example (1) (1).jpg"
image = cv2.imread(image_path)
image_rgb = cv2.cvtColor(image,cv2.COLOR_BGR2RGB)

height,width,_ = image_rgb.shape
r1_w,r1_h = 150,150
top_left1 = (20,20)
bottom_right1 = (top_left1[0]+r1_w,top_left1[1]+r1_h)
cv2.rectangle(image_rgb,top_left1,bottom_right1,(0,255,255),3)

r2_w,r2_h = 200,150
top_left2 = (width - r2_w - 20,height - r2_h - 20)
bottom_right2 = (top_left2[0]+r2_w,top_left2[1]+r2_h)
cv2.rectangle(image_rgb,top_left2,bottom_right2,(255,0,255),-1)

c1_x = top_left1[0] + r1_w // 2
c1_y = top_left1[1] + r1_h // 2
cv2.circle(image_rgb,(c1_x,c1_y),20,(0,255,255),-1)

cv2.line(image_rgb,(c1_x,c1_y),(top_left2[0]+r2_w,top_left2[1]+r2_h),(0,255,0),3)

font = cv2.FONT_HERSHEY_COMPLEX
cv2.putText(image_rgb,"Hello How Are You",(top_left1[0],top_left1[1]+50),font,3,(255,255,255),5,cv2.LINE_AA)


arrow_start = (width-50,20)
arrow_end = (width-50,height-20)
cv2.arrowedLine(image_rgb,arrow_start,arrow_end,(255,255,0),3,tipLength = 0.05)

plt.figure(figsize = (12,8))
plt.imshow(image_rgb)
plt.title("Annotated Image")
plt.show()