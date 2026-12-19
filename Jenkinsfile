pipeline {
  agent any
  stages {
    stage('Construir') { steps { sh 'docker build -t minimarket-test .' } }
    stage('Desplegar') {
      steps {
        withCredentials([file(credentialsId: 'minimarket-env', variable: 'ENVFILE')]) {
          sh 'docker compose --env-file "$ENVFILE" up -d --build'
        }
      }
    }
  }
}
