
<template>
  <div class="register-page">

    <!-- NAVBAR -->
    <nav class="navbar">
      <RouterLink to="/" class="logo">SHAMA</RouterLink>

      <div class="nav-right">
        <span>Already have an account?</span>
        <RouterLink to="/login" class="login-link">
          Login
        </RouterLink>
      </div>
    </nav>

    <!-- REGISTRATION SECTION -->
    <main class="register-container">

      <section class="register-card" style="position: relative;top: -50px;">

        <div class="heading">
          <p class="eyebrow">JOIN SHAMA</p>

          <h1>Let's get <span>connected.</span></h1>

          <p class="subtitle">
            Create your account and start connecting your people.
          </p>
        </div>

        <form @submit.prevent="regiser" >

          <!-- FULL NAME -->
          <div class="form-group">
            <label for="name">Full name</label>

            <input
              id="name"
              type="text"
              placeholder="Enter your full name"
              autocomplete="name"
              required
              v-model="formdata.name"
            />
          </div>

          <!-- EMAIL -->
          <div class="form-group">
            <label for="email">Email address</label>

            <input
              id="email"
              type="email"
              placeholder="you@example.com"
              autocomplete="email"
              required
              v-model="formdata.email"
            />
          </div>

          <!-- PHONE NUMBER -->
          <div class="form-group">
            <label for="phone">Phone number</label>

            <input
              id="phone"
              type="tel"
              placeholder="Enter your phone number"
              autocomplete="tel"
              required
              v-model="formdata.phone_number"
            />
          </div>

          <!-- PASSWORD -->
          <div class="form-group">
            <label for="password">Password</label>

            <input
              id="password"
              type="password"
              placeholder="Create a password"
              autocomplete="new-password"
              required
              v-model="formdata.password"
            />
          </div>




          <!-- REGISTER BUTTON -->
          <button type="submit" class="register-button">
            Create account
            <span>→</span>
          </button>

        </form>

        <p class="login-text" style="position: relative;top: 10px;">
          Already a member?
          <RouterLink to="/login">Sign in</RouterLink>
        </p>

      </section>

      <p class="bottom-text" style="position: relative;top: -90px;">
        Every Voice, Connected.
      </p>

    </main>

  </div>
</template>

<script>
export default {
    data(){
        return{
            formdata:{
                name:'Bhavana',
                email:'bhavna@gmail.com',
                password:'9989506414',
                phone_number:'+91 9989506414'
            }
        }

    },
    methods:{
        async regiser(){
            try{
                const response=await fetch('http://127.0.0.1:5000/register',{
                method:"POST",
                headers:{
                    "Content-Type": "application/json"
                },
                body:JSON.stringify(this.formdata)
            });
            const data= await response.json()
            if(data.message==='Registered successfully!'){
                setTimeout(()=>{
                    this.$router.push('/login')
                },1000)
            }else if(data.message==='User Already Exists'){
                alert(data.message)
                setTimeout(()=>{
                    this.$router.push('/login')
                },500)
            }
            else{
                alert(data.message)
            }
            }catch(error){
                alert('Failed to Fetch')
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

.register-page {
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

.login-link {
  color: #171717;
  font-weight: 700;
  text-decoration: none;
}

/* REGISTER CONTAINER */

.register-container {
  min-height: calc(100vh - 90px);
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  padding: 40px 20px;
}

.register-card {
  width: 100%;
  max-width: 470px;
  background: #fff;
  border: 1px solid #e9e9e6;
  border-radius: 25px;
  padding: 40px 45px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.04);
}

/* HEADING */

.heading {
  margin-bottom: 30px;
}

.eyebrow {
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 2px;
  color: #888;
  margin-bottom: 16px;
}

.heading h1 {
  font-family: 'Manrope', sans-serif;
  font-size: 34px;
  line-height: 1.25;
  letter-spacing: -1.5px;
  font-weight: 800;
  margin-bottom: 12px;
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
  margin-bottom: 19px;
}

.form-group label {
  display: block;
  font-size: 13px;
  font-weight: 600;
  margin-bottom: 9px;
}

.form-group input {
  width: 100%;
  height: 49px;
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

/* TERMS */

.terms-row {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  margin: 24px 0;
}

.terms-row input {
  margin-top: 3px;
  accent-color: #171717;
  flex-shrink: 0;
}

.terms-row label {
  color: #888;
  font-size: 11px;
  line-height: 1.7;
}

.terms-row a {
  color: #171717;
  font-weight: 600;
  text-decoration: none;
}

/* REGISTER BUTTON */

.register-button {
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

.register-button:hover {
  background: #444;
  transform: translateY(-2px);
}

.register-button span {
  font-size: 17px;
}

/* DIVIDER */

.divider {
  display: flex;
  align-items: center;
  gap: 15px;
  margin: 27px 0;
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

/* LOGIN LINK */

.login-text {
  text-align: center;
  color: #888;
  font-size: 12px;
}

.login-text a {
  color: #171717;
  font-weight: 700;
  text-decoration: none;
  margin-left: 3px;
}

/* FOOTER */

.bottom-text {
  margin-top: 25px;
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

  .register-card {
    padding: 30px 24px;
    border-radius: 20px;
  }

  .heading h1 {
    font-size: 29px;
  }

  .register-container {
    padding: 30px 18px;
  }
}
</style>
