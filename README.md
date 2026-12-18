This is a project to practice my devops skills

It has Python Fastapi code
Docker is used to run the code so that it works everywhere
I used Jenkins for CI/CD so that it always gets checked and redeployed to aws server
Latest release is working on AWS server
Terraform and Ansible were also implemented for automation of settings and installations on server
At the end when everything is working I have connected ip adress of my running app to Duckdns domain name
 

You can try to run it on your local machine using these commands:

1. Clone the repository
'''bash
git clone https://github.com/iboooo2427-git-hub/Practice.git
'''
2. Navigate to the project folder
'''bash
cd Practice
'''
3. Run the docker container
'''bash
docker build -t my-fastapi-app . &&
docker rm fastapi-container || true &&
docker run -d -p 8000:8000 --name fastapi-container my-fastapi-app
'''

After running commands you can open the application locally

Open 'http://localhost:8000' in your browser

