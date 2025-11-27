# 🚀 100 Days of Docker – POC #3
## 🧪 Task: Run Ubuntu Container & Execute Commands

---

## 📸 Screenshot 1 – Make and change the directory 

![Screenshot 1](image1.png)

### 📝 Explanation:
In this step, you are changing your directory by using the 'cd' command, and make a directory(using 'mkdir') named "apprelateimage"
and now change the directory again using 'cd' to involve the directory you have just created.

---

## 📸 Screenshot 2,2a – Make an html file in notepad

![Screenshot 2](image2.png)
![Screenshot 2a](image2-a.png)


### 📝 Explanation:
Here, you make up an HTML file in the name 'image.html' and type  the HTML code given in the image.This is what you will be receiving as output in the following URL .


## 📸 Screenshot 3, 3a– Creating a file in notepad 

![Screenshot 3](image3.png)
![Screenshot 3a](image3-a.png)

### 📝 Explanation:
Now, in here you create a file in notepad named 'dockerfile3.txt'
and paste the content in the image 
CONTENT IN IMAGE :
   NGINX is a web server → it serves HTML files.
   Here, I use Nginx as the base image for my Docker image, and then I copy my webpage into Nginx so it can display it correctly.
COPY-is the command , image,html-the webpage in your system ,/usr/share/nginx/html/index.html → the location inside the Nginx container where the website file must be placed
---

## 📸 Screenshot 4,5,6,7 – Check what contents are in the directory and renaming :

![Screenshot 4](image4.png)
![Screenshot 5](image5.png)
![Screenshot 6](image6.png)
![Screenshot 7](image7.png)



### 📝 Explanation:
-dir
To check the files in your current folder.
To confirm Dockerfile and index.html are present before building.
-rename 
 image.html → index.html
Nginx automatically loads index.html as the homepage.
Without renaming, the page won’t display by default.

Dockerfile3.txt → Dockerfile
Docker only reads files named Dockerfile.
If not renamed, Docker cannot build the image.
----

## 📸 Screenshot 8 – Building your image in docker

![Screenshot 8](image8.png)

### 📝 Explanation:
docker build -t myfirstimage .  =
>>docker build - to create an image.
>>-t means “give a name to my image”.
>>myfirstimage - is the name you are giving.
>>. - says it to use the current folder or file.
---

## 📸 Screenshot 9 – How to Run Your Docker Container in the Background and See Your Nginx Website on localhost:8080

![Screenshot 9](image9.png)

### 📝 Explanation:
docker run -d -p 8080:80 myfirstimage :
>>>docker run -the container you want to run
>>> -d = in detached mode whithout interrupting the terminal , that is in background
>>> -p = prt.no 8080-your system's port number and 80 - containers port 
>>> myfistimage - image you want to do all this with
---

## 📸 Screenshot 10 – TO check if the details

![Screenshot 10](image10.png)

### 📝 Explanation:
here you will see the output in http://localhost:8080/index.html in browser
and also the container and image created in Docker Desktop
Shows all running containers on your system.
Displays container ID, image, status, and ports.
---


## 📸 Screenshot 11,12,13 – Exiting the Container

![Screenshot 11](image10.png)
![Screenshot 12](image11.png)
![Screenshot 13](image12.png)

### 📝 Explanation:
here you will see the output in http://localhost:8080/index.html in browser
and also the container and image created in Docker Desktop

---

SUMMARY:
In this POC, I learned how to:

1.Create a Dockerfile using Nginx as the base image
2.Copy my webpage (index.html) into the container
3.Build the image with docker build -t myfirstimage .
4.Run the container with docker run -d -p 8080:80 myfirstimage
5.View the webpage at http://localhost:8080
