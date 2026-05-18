pipeline {
    agent any

    stages {

        stage('Clone Code') {
            steps {
                git branch: 'main', url: 'https://github.com/NSKiru-thiga77/Monitoring_CICD.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t devops-monitoring-app .'
            }
        }

        stage('Run Container') {
            steps {
                sh '''
                docker rm -f monitoring-app || true
                docker run -d -p 8081:8081 \
                --name monitoring-app devops-monitoring-app
                '''
            }
        }
    }
}