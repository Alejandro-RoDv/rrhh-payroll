pipeline {
  agent any

  stages {
    stage('Checkout') {
      steps {
        checkout scm
      }
    }

    stage('Instalar dependencias') {
      steps {
        bat '''
        if exist venv rmdir /s /q venv
        py -3 -m venv venv
        call venv\\Scripts\\activate
        python -m pip install --upgrade pip
        pip install -r requirements.txt
        '''
      }
    }

    stage('Ejecutar tests (pytest)') {
      steps {
        bat '''
        call venv\\Scripts\\activate
        pytest -q --maxfail=1 --disable-warnings --junitxml=reports\\junit_results.xml
        '''
      }
      post {
        always {
          junit 'reports/junit_results.xml'
          archiveArtifacts artifacts: 'reports/**', fingerprint: true
        }
      }
    }
  }

  post {
    success {
      echo '✅ Todo correcto, los tests han pasado.'
    }
    failure {
      echo '❌ Fallaron los tests, revisa el log.'
    }
  }
}