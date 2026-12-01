
pipeline {
    agent any

    environment {
        PYTHON = '/usr/bin/python3'
    }

    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out source code...'
                checkout scm
            }
        }

        stage('Run Tests') {
            steps {
                echo 'Running unit tests...'
                sh '''
                    ${PYTHON} -m unittest discover -s tests -v
                '''
            }
        }

        stage('Run Application') {
            steps {
                sh "${PYTHON} app.py"
            }
        }

        stage('Docker Deployment') {
            steps {
                sh '''
                    docker build -t cicd-jenkins:latest .
                    docker rm -f cicd-jenkins || true
                    docker run -d \
                        --name cicd-jenkins \
                        --restart unless-stopped \
                        cicd-jenkins:latest

                    sleep 2
                    docker logs cicd-jenkins
                '''
            }
        }
    }

    post {
        success {
            echo 'Pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed!'
        }
    }
}
