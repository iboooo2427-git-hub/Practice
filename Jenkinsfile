pipeline {
    agent any

    stages {
        stage('Build Docker Image') {
            steps {
                sh 'docker build -t main-app .'
            }
        }
        stage('Run Docker Container') {
            steps {
                sh 'docker run --rm main-app'
            }
        }
    }
}