pipeline {
    agent any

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
    }
}