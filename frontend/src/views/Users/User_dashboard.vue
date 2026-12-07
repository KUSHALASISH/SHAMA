<template>
  <div class="dashboard">

    <!-- SIDEBAR -->
    <aside class="sidebar">

      <!-- SIDEBAR HEADER -->
      <div class="sidebar-header">
        <RouterLink to="/user_dashboard" class="logo">SHAMA</RouterLink>

        <div class="header-actions">
          <button class="profile-button">{{ initial_name }}</button>
        </div>
      </div>

      <!-- SEARCH -->
      <div class="search-container">
        <input
          type="text"
          placeholder="Search or start a new conversation"
          v-model="search_query"
          @input="search"
        />
      </div>

      <!-- CHAT LIST -->
     <div class="chat-list">
    <div
        class="chat-item"
        v-for="user in users_data"
        :key="user.id"
        @click="SelectUser(user)"
    >
        <div class="chat-avatar">
            {{ user.name.charAt(0).toUpperCase() }}
        </div>

        <div class="chat-details">
            <div class="chat-top">
                <h3>{{ user.name }}</h3>
            </div>
            <div class="chat-bottom">
                <p>{{ user.phone_number }}</p>
            </div>
        </div>

    </div>
      <div v-if="had_searched && users_data.length===0">
        <h3 style="position: relative;left: 70px;">No Users found</h3>
    </div>
</div>
      <!-- SIDEBAR FOOTER -->
      <div class="sidebar-footer">
        <p>Every Voice, Connected.</p>
      </div>

    </aside>


    <!-- MAIN CHAT AREA -->
    <main class="chat-area" v-if="selected_user">

      <!-- CHAT HEADER -->
      <header class="chat-header">

        <div class="active-user">

          <div class="chat-avatar">{{ selected_user.name[0] }}</div>

          <div class="active-user-info">
            <h3>{{ selected_user.name  }}</h3>
          </div>

        </div>

        <div class="chat-header-actions">
          <button class="call-button">
            Voice call
          </button>

          <button class="call-button">
            Video call
          </button>
          <button class="call-button" @click="logout">
            Logout
          </button>

        </div>

      </header>


      <!-- MESSAGES -->
    <section class="messages-area">

    <div
        v-for="mes in messages_data"
        :key="mes.message_id"
        class="message"
        :class="mes.sender_id === selected_user.id ? 'received' : 'sent'"
    >
        <p>{{ mes.message }}</p>

        <span class="message-time">
            {{ mes.time }}
        </span>

    </div>

</section>


      <!-- MESSAGE INPUT -->
      <footer class="message-composer">


        <input
          type="text"
          placeholder="Type a message..."
          v-model="message"
        />

        <button class="send-button" title="Send message" @click="sendMessage">
          ↑
        </button>

      </footer>

    </main>
   <main
  v-else
  style="flex: 1; position: relative; display: flex; align-items: center; justify-content: center; background: #f7f7f5; text-align: center;"
>
  <!-- Logout Button -->
  <button
    @click="logout"
    
    style="position: absolute; top: 20px; right: 25px; padding: 10px 20px; border: 1px solid #e5e5e2; background: white; color: #333; border-radius: 25px; font-size: 12px; font-weight: 600; cursor: pointer;"
    class="call-button"
  >
    Logout
  </button>

  <!-- Empty State -->
  <div style="max-width: 340px; padding: 25px;">
    <div style="font-size: 42px; color: #aaa; margin-bottom: 20px;">✉</div>

    <h2 style="font-size: 21px; font-weight: 700; color: #171717; margin-bottom: 10px;">
      Select a conversation
    </h2>

    <p style="font-size: 13px; line-height: 1.7; color: #999;">
      Choose someone from your contacts and start a conversation.
    </p>
  </div>
</main>

  </div>
</template>
<script>
import { API_URL } from '@/config'
import { io } from 'socket.io-client'
const socket= io(API_URL + '/chat',{
  autoConnect:false,
  reconnection:false 
});

export default {
  
  data(){
    return {
     
      message:'kushal',  // to send messages
      initial_name:'k', //for the current user logo

      //both used for search query
      had_searched:false,
      search_query:'', 
      users_data:[], // searched userslist

      //to text selected user
      selected_user:null,

      //messages history with sender and receiver
      messages_data:[],

    }

  },
  methods:{
   async SelectUser(user){
    this.selected_user = user

    const token = localStorage.getItem('token')

    const response = await fetch(API_URL + '/user/history/'+user.id,{
        method:"GET",
        headers:{
            "Content-Type":"application/json",
            "Authorization":"Bearer "+token
        }
    })

    const data = await response.json()

    if(response.ok){
        this.messages_data = data.messages
    }else{
        console.log(data.message)
    }
},




    async search(){ //used for searching a user
      if (!this.search_query.trim()) {
    this.users_data = []
    this.had_searched = false
    return
  }
      this.had_searched=true
      const token=localStorage.getItem('token')
      const response = await fetch(`${API_URL}/search/users?q=${this.search_query}`,{
        method:"GET",
        headers:{
          'Content-Type':'application/json',
          "Authorization":"Bearer "+token
        }
      });
      const data= await response.json()
      if(response.ok){
        this.users_data=data.users_data || []
      }else{
        console.log(data.message)
      }
      
    },




    sendMessage(){ //sending message to the user 
        if (!this.message.trim() || !this.selected_user) {
            return
        }

        socket.emit('send_message', {
            receiver_id:this.selected_user.id,
            message: this.message
        })

        this.message = ''
    },
    handleNewMessage(data){
      if(this.selected_user && (data.sender_id===this.selected_user.id || data.receiver_id===this.selected_user.id)){
        this.messages_data.push(data)
      }
    },



    auth(){ //for authentication
      const token =localStorage.getItem('token')
      const email=localStorage.getItem('email')
      if(token && email){
              this.initial_name=email.charAt(0)
        return true
      }else{
        this.$router.push('/login')
        return false 
      }
    },


    logout(){ //logout
      socket.disconnect()
      localStorage.removeItem('token')
      localStorage.removeItem('email')
      this.$router.push('/login')
    }
      

  },
  beforeUnmount() {
    socket.disconnect();
  },
  mounted(){
    if (this.auth()){
      socket.auth={
        token: localStorage.getItem('token')

      }
      socket.on('new_message', this.handleNewMessage)
      socket.connect()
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

.dashboard {
  height: 100vh;
  width: 100%;
  display: flex;
  overflow: hidden;
  background: #f7f7f5;
  color: #171717;
  font-family: 'DM Sans', sans-serif;
}

/* SIDEBAR */

.sidebar {
  width: 390px;
  min-width: 320px;
  height: 100%;
  background: #fff;
  border-right: 1px solid #e9e9e6;
  display: flex;
  flex-direction: column;
}

/* SIDEBAR HEADER */

.sidebar-header {
  height: 76px;
  padding: 0 23px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 1px solid #eeeeeb;
}

.logo {
  font-family: 'Manrope', sans-serif;
  font-size: 27px;
  font-weight: 800;
  letter-spacing: -2px;
  color: #171717;
  text-decoration: none;
}

.header-actions {
  display: flex;
  align-items: center;
  gap: 15px;
}

.text-action {
  width: 34px;
  height: 34px;
  border: 1px solid #e5e5e2;
  border-radius: 50%;
  background: white;
  color: #171717;
  font-size: 23px;
  cursor: pointer;
}

.profile-button {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  border: none;
  background: #171717;
  color: white;
  font-weight: 700;
  cursor: pointer;
}

/* SEARCH */

.search-container {
  padding: 18px 20px 12px;
}

.search-container input {
  width: 100%;
  height: 43px;
  padding: 0 17px;
  border: 1px solid #e9e9e6;
  border-radius: 12px;
  outline: none;
  background: #f7f7f5;
  font-family: inherit;
  font-size: 12px;
}

.search-container input:focus {
  border-color: #999;
}

.search-container input::placeholder {
  color: #aaa;
}

/* FILTERS */

.chat-filters {
  display: flex;
  gap: 9px;
  padding: 5px 20px 16px;
}

.filter {
  padding: 8px 16px;
  border-radius: 20px;
  border: 1px solid #e9e9e6;
  background: white;
  color: #777;
  font-family: inherit;
  font-size: 11px;
  cursor: pointer;
}

.filter.active {
  background: #171717;
  color: white;
  border-color: #171717;
}

/* CHAT LIST */

.chat-list {
  flex: 1;
  overflow-y: auto;
}

.chat-item {
  display: flex;
  align-items: center;
  gap: 13px;
  padding: 16px 20px;
  cursor: pointer;
  border-bottom: 1px solid #f1f1ee;
  transition: background 0.2s;
}

.chat-item:hover {
  background: #f7f7f5;
}

.chat-item.selected {
  background: #f3f3f0;
}

.chat-avatar {
  width: 46px;
  height: 46px;
  min-width: 46px;
  border-radius: 50%;
  background: #e8e8e5;
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: 'Manrope', sans-serif;
  font-size: 16px;
  font-weight: 800;
  color: #333;
}

.avatar-two {
  background: #e5e5e2;
}

.avatar-three {
  background: #eeeeeb;
}

.avatar-four {
  background: #dededb;
}

.avatar-five {
  background: #e9e9e6;
}

.avatar-six {
  background: #e2e2df;
}

.chat-details {
  flex: 1;
  min-width: 0;
}

.chat-top,
.chat-bottom {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
}

.chat-top {
  margin-bottom: 7px;
}

.chat-top h3 {
  font-size: 13px;
  font-weight: 700;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.chat-time {
  color: #aaa;
  font-size: 10px;
  white-space: nowrap;
}

.chat-bottom p {
  color: #888;
  font-size: 11px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.unread-count {
  min-width: 19px;
  height: 19px;
  padding: 0 5px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  background: #171717;
  color: white;
  font-size: 10px;
}

/* SIDEBAR FOOTER */

.sidebar-footer {
  padding: 17px;
  border-top: 1px solid #eeeeeb;
  text-align: center;
}

.sidebar-footer p {
  color: #aaa;
  font-size: 10px;
  letter-spacing: 0.5px;
}

/* MAIN CHAT AREA */

.chat-area {
  flex: 1;
  min-width: 0;
  height: 100%;
  display: flex;
  flex-direction: column;
  background: #f7f7f5;
}

/* CHAT HEADER */

.chat-header {
  height: 76px;
  min-height: 76px;
  background: white;
  border-bottom: 1px solid #e9e9e6;
  padding: 0 30px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.active-user {
  display: flex;
  align-items: center;
  gap: 13px;
}

.active-user-info h3 {
  font-size: 14px;
  font-weight: 700;
  margin-bottom: 5px;
}

.active-user-info p {
  color: #999;
  font-size: 11px;
}

.online-dot {
  width: 7px;
  height: 7px;
  display: inline-block;
  border-radius: 50%;
  background: #555;
  margin-right: 4px;
}

.chat-header-actions {
  display: flex;
  align-items: center;
  gap: 10px;
}

.call-button {
  padding: 10px 17px;
  border: 1px solid #e5e5e2;
  background: white;
  color: #333;
  border-radius: 25px;
  font-family: inherit;
  font-size: 11px;
  font-weight: 600;
  cursor: pointer;
  transition: 0.2s;
}

.call-button:hover {
  background: #f1f1ee;
}

.more-button {
  width: 34px;
  height: 34px;
  border: 1px solid #e5e5e2;
  background: white;
  border-radius: 50%;
  font-size: 12px;
  cursor: pointer;
}

/* MESSAGES AREA */

.messages-area {
  flex: 1;
  overflow-y: auto;
  padding: 35px 7%;
  display: flex;
  flex-direction: column;
  gap: 17px;
}

/* DATE DIVIDER */

.date-divider {
  display: flex;
  justify-content: center;
  margin-bottom: 20px;
}

.date-divider span {
  padding: 8px 17px;
  border: 1px solid #e9e9e6;
  border-radius: 20px;
  background: white;
  color: #999;
  font-size: 9px;
  letter-spacing: 1px;
}

/* MESSAGE BUBBLES */

.message {
  max-width: 65%;
  padding: 13px 17px 9px;
  border-radius: 16px;
  font-size: 12px;
  line-height: 1.7;
  box-shadow: 0 2px 5px rgba(0, 0, 0, 0.02);
}

.message p {
  overflow-wrap: anywhere;
}

.received {
  align-self: flex-start;
  background: white;
  color: #333;
  border: 1px solid #ededeb;
  border-bottom-left-radius: 4px;
}

.sent {
  align-self: flex-end;
  background: #171717;
  color: white;
  border-bottom-right-radius: 4px;
}

.message-time {
  display: block;
  text-align: right;
  margin-top: 5px;
  font-size: 9px;
  color: #aaa;
}

/* MESSAGE COMPOSER */

.message-composer {
  min-height: 83px;
  padding: 15px 30px;
  display: flex;
  align-items: center;
  gap: 13px;
  background: white;
  border-top: 1px solid #e9e9e6;
}

.message-composer input {
  flex: 1;
  height: 48px;
  border: 1px solid #e9e9e6;
  border-radius: 30px;
  outline: none;
  padding: 0 20px;
  font-family: inherit;
  font-size: 12px;
  background: #f7f7f5;
}

.message-composer input:focus {
  border-color: #999;
}

.message-composer input::placeholder {
  color: #aaa;
}

.attach-button,
.send-button {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  cursor: pointer;
  display: flex;
  justify-content: center;
  align-items: center;
}

.attach-button {
  border: 1px solid #e5e5e2;
  background: white;
  font-size: 23px;
  color: #555;
}

.send-button {
  border: none;
  background: #171717;
  color: white;
  font-size: 20px;
  transition: 0.2s;
}

.send-button:hover {
  background: #444;
}

/* RESPONSIVE */

@media (max-width: 850px) {
  .sidebar {
    width: 320px;
    min-width: 280px;
  }

  .chat-header {
    padding: 0 18px;
  }

  .messages-area {
    padding: 30px 5%;
  }

  .chat-header-actions {
    gap: 6px;
  }

  .call-button {
    padding: 9px 11px;
    font-size: 10px;
  }
}

@media (max-width: 600px) {
  .sidebar {
    width: 100%;
    min-width: 0;
  }

  .chat-area {
    display: none;
  }

  .sidebar-header {
    padding: 0 20px;
  }

  .chat-item {
    padding: 16px 18px;
  }
}
</style>
