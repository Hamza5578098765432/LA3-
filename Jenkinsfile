pipeline {
    agent any

    stages {
        stage('Build Docker Image') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-credentials',
                    usernameVariable: 'DOCKERHUB_USERNAME',
                    passwordVariable: 'DOCKERHUB_PASSWORD'
                )]) {
                    script {
                        env.IMAGE_NAME = "${DOCKERHUB_USERNAME}/cicd-build-predictor:${BUILD_NUMBER}"
                        docker.build(env.IMAGE_NAME)
                    }
                }
            }
        }

        stage('Push Docker Image') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-credentials',
                    usernameVariable: 'DOCKERHUB_USERNAME',
                    passwordVariable: 'DOCKERHUB_PASSWORD'
                )]) {
                    script {
                        def image = docker.image(env.IMAGE_NAME)
                        docker.withRegistry('', 'dockerhub-credentials') {
                            image.push()
                        }
                    }
                }
            }
        }

        stage('Deploy Application') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-credentials',
                    usernameVariable: 'DOCKERHUB_USERNAME',
                    passwordVariable: 'DOCKERHUB_PASSWORD'
                )]) {
                    sh 'IMAGE_NAME="$DOCKERHUB_USERNAME/cicd-build-predictor:$BUILD_NUMBER" docker compose up --pull always --abort-on-container-exit'
                }
            }
        }
    }
}
