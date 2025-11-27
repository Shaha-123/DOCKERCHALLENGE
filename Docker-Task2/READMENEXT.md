# 🚀 100 Days of Docker – POC #2  
## 🧪 Task: Run Ubuntu Container & Execute Commands

---

## 📸 Screenshot 1 – Check docker Version

![Screenshot 1](image1.png)

### 📝 Explanation:
In this step, your Docker version is said to be returning an error as your Docker Desktop is not running, so 
you open Docker Desktop and see in the bottom whether your Docker engine is running.

---

## 📸 Screenshot 2 – Return the Docker version with more details

![Screenshot 2](image2.png)

### 📝 Explanation:
This returns you the docker version you have installed along with server and client side.


## 📸 Screenshot 3 – To pull image

![Screenshot 3](image3.png)

### 📝 Explanation:
docker pull ubuntu
so this is used to pull(command to download the image) the image from the docker hub and give it to the computer or system and ubuntu(officially linux image) from the hub .
---

## 📸 Screenshot 4 – Runs command in Bash

![Screenshot 4](image4.png)

### 📝 Explanation:
- docker run i said to be a command used to start or create a new container from an image , 
-'it' lets you be interactive with container and i-for interactive(keeps open to write up commands) and t-terminal 
 -ubuntu -this decides which image to use , here I have used to official Linux image,
 bash - this is command line window for letting you type commands in the container.
---

## 📸 Screenshot 5 – command1

![Screenshot 5](image5.png)

### 📝 Explanation:
pwd - Print Working Directory
In here, it tells you, where you are in the Linux File System 
Output : / - shows you are in the root directory

---

## 📸 Screenshot 6 – command2

![Screenshot 6](image6.png)

### 📝 Explanation:
ls- lists all the files and folders in the current directory.

---

## 📸 Screenshot 5 – Exiting the Container

![Screenshot 5](image5.png)

### 📝 Explanation:
exit - closes the bash shell and stops the running container.
---

##  Summary
In this POC, I learned how to:
- Pull and run an Ubuntu Docker image  
- Enter the container in interactive mode  
- Run basic Linux commands inside Docker  
- Exit the container safely  

