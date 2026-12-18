# This is a project to practice my devops skills


## Architecture and tech stack

- **Application:** It has Python Fastapi code
- **Containerization:** Docker is used to run the code so that it works everywhere
- **CI/CD:** I used Jenkins for CI/CD so that it always gets checked and redeployed to AWS server
- **Infrastructure & Configuration:** Terraform and Ansible were also implemented for automation of settings and installations on server
- **Hosting & DNS:** I have deployed the application to AWS server and connected ip adress of my running app to Duckdns domain name


## You can try to run it on your local machine using these commands:

1. **Clone the repository**
```bash
git clone https://github.com/iboooo2427-git-hub/Practice.git
```
2. **Navigate to the project folder**
```bash
cd Practice
```
3. **Run the docker container**
```bash
docker build -t my-fastapi-app . &&
docker rm fastapi-container || true &&
docker run -d -p 8000:8000 --name fastapi-container my-fastapi-app
```
4. **Autorun feature**
```bash
bash run.sh
```

## After running commands you can open the application locally

Visit [http://localhost:8000](http://localhost:8000) in your browser

