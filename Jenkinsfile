pipeline {

    agent any

    environment {
        IMAGE_NAME = "campuspulse"
        CONTAINER_NAME = "campuspulse-container"
    }

    stages {

        stage('1. GitHub Checkout') {
            steps {
                echo 'Downloading CampusPulse source code'
                checkout scm
            }
        }

        stage('2. Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install -r requirements.txt
                    .venv/bin/pip install pytest
                '''
            }
        }

        stage('3. Automated Testing') {
            steps {
                sh '''
                    .venv/bin/python -m pytest tests/ -v
                '''
            }
        }

        stage('4. Docker Build') {
            steps {
                sh '''
                    docker build -t campuspulse:latest .
                '''
            }
        }

        stage('5. Application Deployment') {
            steps {
                sh '''
                    docker rm -f campuspulse-container || true

                    docker run -d \
                    --name campuspulse-container \
                    -p 5000:5000 \
                    -v campuspulse-data:/data \
                    --restart unless-stopped \
                    campuspulse:latest
                '''
            }
        }

        stage('6. Health Monitoring') {
            steps {
                sh '''
                    sleep 10

                    python3 -c "import urllib.request; print(urllib.request.urlopen('http://host.docker.internal:5000/', timeout=10).status)"
                '''
            }
        }
    }

    post {
        success {
            echo 'SUCCESS: CampusPulse deployed successfully!'
        }

        failure {
            echo 'FAILED: Check Jenkins console output.'
        }
    }
}