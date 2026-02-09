import React from 'react';
import AuthForms from '../components/AuthForms';
import styles from '../../styles/Auth.module.css';

const Register = () => {
  const handleAuthSuccess = (authData) => {
    // Redirect to chat page on successful registration
    window.location.href = '/chat';
  };

  return (
    <div className={styles.registerPage}>
      <div className={styles.authContainer}>
        <div className={styles.authWrapper}>
          <h1>Register for Task Assistant</h1>
          <AuthForms onAuthSuccess={handleAuthSuccess} isLogin={false} />
        </div>
      </div>
    </div>
  );
};

export default Register;