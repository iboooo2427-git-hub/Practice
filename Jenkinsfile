pipeline {
    agent any

    environment {
        EC2_HOST = '13.239.3.178'       
        EC2_USER = 'ubuntu'             
        APP_DIR  = '~/my-app'            // Replace with your project folder on EC2
    }

    stages {
        stage('Build Docker Image') {
            steps {
                sh 'docker build -t my-fastapi-app .'
            }
        }
        stage('Run Docker Container') {
            steps {
                sh '''
                    docker rm -f fastapi-container || true
                    docker run -d --name fastapi-container -p 8000:8000 my-fastapi-app
                '''
            }
        }
        stage('Deploy to AWS') {
            steps {
                sshagent(credentials: ['aws-ec2-ssh-key']) {
                    sh '''
                        ssh -o StrictHostKeyChecking=no ${EC2_USER}@${EC2_HOST} "
                            cd ${APP_DIR} &&
                            git pull origin main &&
                            docker build -t my-fastapi-app:latest . &&
                            docker rm -f fastapi-container || true &&
                            docker run -d --name fastapi-container -p 8000:8000 my-fastapi-app:latest
                        "
                    '''
                }
            }
        }
    }
}