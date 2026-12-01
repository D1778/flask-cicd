pipeline {
    agent any

    options {
        buildDiscarder(logRotator(numToKeepStr: '10'))
        disableConcurrentBuilds()
    }

    triggers {
        // look for new commits every 2 minutes
        pollSCM('H/2 * * * *')
    }

    environment {
        IMAGE_NAME = 'flask-cicd'
        CONTAINER  = 'flask-cicd-app'
        HOST_PORT  = '8081'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                sh 'git log -1 --oneline'
            }
        }

        stage('Test') {
            steps {
                // the Dockerfile "test" stage runs pytest; a failing test fails this stage
                sh 'docker build --target test -t ${IMAGE_NAME}:test .'
            }
        }

        stage('Build') {
            steps {
                sh 'docker build --target final --build-arg GIT_SHA=${GIT_COMMIT} --build-arg APP_VERSION=build-${BUILD_NUMBER} -t ${IMAGE_NAME}:${BUILD_NUMBER} -t ${IMAGE_NAME}:latest .'
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    docker rm -f ${CONTAINER} || true
                    docker run -d --name ${CONTAINER} -p ${HOST_PORT}:5000 ${IMAGE_NAME}:${BUILD_NUMBER}
                '''
            }
        }

        stage('Smoke test') {
            steps {
                sh '''
                    sleep 5
                    docker exec ${CONTAINER} python -c "import urllib.request; print(urllib.request.urlopen('http://localhost:5000/health').read())"
                '''
            }
        }
    }

    post {
        success {
            echo "Deployed build ${BUILD_NUMBER}. Open http://localhost:${HOST_PORT}"
        }
        failure {
            echo 'Pipeline failed. Look at the stage that turned red.'
        }
        always {
            sh 'docker image prune -f || true'
        }
    }
}