import React from 'react';
import AuthForms from '../components/AuthForms';
import styles from '../../styles/Auth.module.css';

const Login = () => {
  const handleAuthSuccess = (authData) => {
    // Redirect to chat page on successful login
    window.location.href = '/chat';
  };

  return (
    <div className={styles.loginPage}>
      <div className={styles.authContainer}>
        <div className={styles.authWrapper}>
          <h1>Login to Task Assistant</h1>
          <AuthForms onAuthSuccess={handleAuthSuccess} isLogin={true} />
        </div>
      </div>
    </div>
  );
};

export default Login;