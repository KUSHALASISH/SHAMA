<template>
  <div class="login-page">

    <!-- NAVBAR -->
    <nav class="navbar">
      <RouterLink to="/" class="logo">SHAMA</RouterLink>

      <div class="nav-right">
        <span>Don't have an account?</span>
        <RouterLink to="/register" class="register-link">
          Register
        </RouterLink>
      </div>
    </nav>

    <!-- LOGIN SECTION -->
    <main class="login-container">

      <section class="login-card">

        <div class="heading">
          <h1>Good to see <span>you again.</span></h1>
          <p class="subtitle">
            Sign in to continue your conversations with the people who matter.
          </p>
        </div>

        <form @submit.prevent="login" style="position: relative;top: -19px;">

          <!-- EMAIL -->
          <div class="form-group">
            <label for="email">Email address</label>
            <input
              id="email"
              v-model="formdata.email"
              type="email"
              placeholder="you@example.com"
              autocomplete="email"
              required
            />
          </div>

          <!-- PASSWORD -->
          <div class="form-group">
            <div class="password-heading">
              <label for="password">Password</label>
            </div>

            <div class="password-input">
              <input
                id="password"
                v-model="formdata.password"
                type="password"
                placeholder="Enter your password"
                autocomplete="current-password"
                required
              />

            </div>
          </div>


          <!-- SUBMIT -->
          <button type="submit" class="login-button">
            Sign in
            <span>→</span>
          </button>

        </form>

        <p class="register-text" style="position: relative;top: -9px;">
          New to SHAMA?
          <RouterLink to="/register">Create an account</RouterLink>
        </p>
        <p style="margin-left: 25%; color: red;">{{ message }}</p>

      </section>

      <p class="bottom-text" style="position: relative; top: -150px;">
        Every Voice, Connected.
      </p>

    </main>

  </div>
</template>

<script>
import { API_URL } from '@/config'
export default{
  data(){
    return{
      message:'',
      formdata:{
        email:'kushalasish.505@gmail.com',
        password:'1234567890',
      }
    }
  },
  methods:{
     async login(){
      const response= await fetch(API_URL + '/login',
      {
        method:'POST',
        headers:{'content-type':'application/json'},
        body:JSON.stringify(this.formdata)
      });
      const data=await response.json()
      this.message = data.message
      // console.log('Status:', response.status)
      // console.log('Response:', data)
      if(response.ok){
        localStorage.setItem('token',data.token);
        localStorage.setItem('email',data.email);

        this.message=data.message
        if(data.message=='Invalid Credentials'){
          alert(data.message)
        }else{
          setTimeout(() =>{
            this.$router.push('/user_dashboard')
          },500)
        }
      }
   
  }
}
}


</script>



<style scoped>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

.login-page {
  min-height: 100vh;
  background: #f7f7f5;
  color: #171717;
  font-family: 'DM Sans', sans-serif;
}

/* NAVBAR */

.navbar {
  max-width: 1280px;
  margin: auto;
  padding: 28px 50px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.logo {
  font-family: 'Manrope', sans-serif;
  font-size: 29px;
  font-weight: 800;
  letter-spacing: -2px;
  color: #171717;
  text-decoration: none;
}

.nav-right {
  display: flex;
  align-items: center;
  gap: 15px;
  font-size: 13px;
  color: #888;
}

.register-link {
  color: #171717;
  font-weight: 700;
  text-decoration: none;
}

/* LOGIN CONTAINER */

.login-container {
   position: relative;
    top: 10px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  padding: 45px 20px;
}

.login-card {
   position: relative;
    top: -90px;

  width: 100%;
  max-width: 460px;
  background: #fff;
  border: 1px solid #e9e9e6;
  border-radius: 25px;
  padding: 45px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.04);
}

/* HEADING */

.heading {
  margin-bottom: 35px;
}

.eyebrow {
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 2px;
  color: #888;
  margin-bottom: 18px;
}

.heading h1 {
  font-family: 'Manrope', sans-serif;
  font-size: 34px;
  line-height: 1.25;
  letter-spacing: -1.5px;
  font-weight: 800;
  margin-bottom: 13px;
}

.heading h1 span {
  color: #999;
}

.subtitle {
  color: #888;
  font-size: 13px;
  line-height: 1.8;
}

/* FORM */

.form-group {
  margin-bottom: 23px;
}

.form-group label {
  display: block;
  font-size: 13px;
  font-weight: 600;
  margin-bottom: 10px;
}

.form-group input {
  width: 100%;
  height: 51px;
  border: 1px solid #dededb;
  border-radius: 11px;
  padding: 0 15px;
  outline: none;
  font-family: inherit;
  font-size: 13px;
  background: #fff;
  color: #171717;
  transition: 0.2s;
}

.form-group input:focus {
  border-color: #171717;
}

.form-group input::placeholder {
  color: #aaa;
}

/* PASSWORD */

.password-heading {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.password-heading a {
  font-size: 11px;
  color: #777;
  text-decoration: none;
  margin-bottom: 10px;
}

.password-input {
  position: relative;
}

.password-input input {
  padding-right: 65px;
}

.show-password {
  position: absolute;
  right: 14px;
  top: 50%;
  transform: translateY(-50%);
  border: none;
  background: none;
  color: #777;
  font-size: 11px;
  font-weight: 600;
  cursor: pointer;
}

/* REMEMBER ME */

.remember-row {
  margin: 4px 0 25px;
}

.remember-label {
  display: flex;
  align-items: center;
  gap: 9px;
  color: #777;
  font-size: 12px;
  cursor: pointer;
}

.remember-label input {
  accent-color: #171717;
  width: 14px;
  height: 14px;
}

/* LOGIN BUTTON */

.login-button {
  width: 100%;
  height: 52px;
  border: none;
  border-radius: 30px;
  background: #171717;
  color: white;
  font-family: inherit;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
  transition: 0.3s;
}

.login-button:hover {
  background: #444;
  transform: translateY(-2px);
}

.login-button span {
  font-size: 17px;
}

/* DIVIDER */

.divider {
  display: flex;
  align-items: center;
  gap: 15px;
  margin: 30px 0;
  color: #aaa;
  font-size: 10px;
}

.divider::before,
.divider::after {
  content: '';
  flex: 1;
  height: 1px;
  background: #eaeae7;
}

/* REGISTER */

.register-text {
  text-align: center;
  color: #888;
  font-size: 12px;
}

.register-text a {
  color: #171717;
  font-weight: 700;
  text-decoration: none;
  margin-left: 3px;
}

/* FOOTER */

.bottom-text {
  margin-top: 30px;
  color: #aaa;
  font-size: 11px;
  letter-spacing: 0.5px;
}

/* RESPONSIVE */

@media (max-width: 600px) {
  .navbar {
    padding: 22px;
  }

  .logo {
    font-size: 24px;
  }

  .nav-right {
    gap: 8px;
    font-size: 10px;
  }

  .login-card {
   
    padding: 30px 24px;
    border-radius: 20px;
  }

  .heading h1 {
    font-size: 29px;
  }

  .login-container {
    padding: 30px 18px;
  }
}
</style>
