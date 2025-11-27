![Docker Task 1 - Terminal Start](images/task1-1.png)
Description: 1. Pull Ubuntu Image

Command: docker pull ubuntu

![Docker Task 2 - Running Commands](images/task1-2.png)
Description: Downloads the latest Ubuntu image locally.

Check: docker images shows Ubuntu.

![Docker Task 1 - Installed Tools](images/task1-3.png)
*Description:* Command: docker run -it ubuntu

Key Point: Starts interactive container. Prompt shows root@<container_id>:/#.


![Docker Task 1 - ](images/task1-3.png)
*Description:* 3. Explore Inside Container

ls → list files

pwd → current directory

whoami → current user (root)


![Docker Task 1 - Installing packages](images/task1-4.png)
Description: apt update → update package index

![Docker Task 1 - Installed Tools](images/task1-5.png)
Description: apt install curl -y → install curl



![Docker Task 1 - Installed Tools](images/task1-6.png)
*Description:* curl google.com → fetch webpage

Key Point: Test installing software and network inside container.

> Exit Container

Command: exit



