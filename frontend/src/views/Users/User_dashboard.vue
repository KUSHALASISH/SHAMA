<template>
  <div class="dashboard" :class="{ 'chat-open': selected_user }">

    <!-- SIDEBAR -->
    <aside class="sidebar">

      <!-- SIDEBAR HEADER -->
      <div class="sidebar-header">
        <RouterLink to="/user_dashboard" class="logo">SHAMA</RouterLink>

        <div class="header-actions">
          <!-- Logout is shown here on mobile, because the empty-state logout is hidden there -->
          <button class="call-button mobile-logout" @click="logout">Logout</button>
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

        <div v-if="had_searched && users_data.length === 0" class="no-users">
          <h3>No Users found</h3>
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
          <!-- Back button: mobile only -->
          <button class="back-button" @click="goBack" aria-label="Back to chats">‹</button>

          <div class="chat-avatar">{{ selected_user.name[0] }}</div>

          <div class="active-user-info">
            <h3>{{ selected_user.name }}</h3>
          </div>
        </div>

        <div class="chat-header-actions">
          <button class="call-button call-extra">Voice call</button>
          <button class="call-button call-extra">Video call</button>
          <button class="call-button" @click="logout">Logout</button>
        </div>

      </header>


      <!-- MESSAGES -->
      <section class="messages-area" ref="messagesArea">
        <div
          v-for="mes in messages_data"
          :key="mes.message_id"
          class="message"
          :class="mes.sender_id === selected_user.id ? 'received' : 'sent'"
        >
          <p>{{ mes.message }}</p>
          <span class="message-time">{{ mes.time }}</span>
        </div>
      </section>


      <!-- MESSAGE INPUT -->
      <footer class="message-composer">
        <input
          type="text"
          placeholder="Type a message..."
          v-model="message"
          @keyup.enter="sendMessage"
        />

        <button class="send-button" title="Send message" @click="sendMessage">
          ↑
        </button>
      </footer>

    </main>

    <!-- EMPTY STATE (desktop and tablet only) -->
    <main v-else class="empty-state">
      <button class="call-button empty-logout" @click="logout">Logout</button>

      <div class="empty-content">
        <div class="empty-icon">✉</div>
        <h2>Select a conversation</h2>
        <p>Choose someone from your contacts and start a conversation.</p>
      </div>
    </main>

  </div>
</template>

<script>
import { API_URL } from '@/config'
import { io } from 'socket.io-client'
const socket = io(API_URL + '/chat', {
  autoConnect: false,
  reconnection: false
});

export default {

  data() {
    return {

      message: 'kushal',  // to send messages
      initial_name: 'k',  // for the current user logo

      // both used for search query
      had_searched: false,
      search_query: '',
      users_data: [],     // searched users list

      // to text selected user
      selected_user: null,

      // messages history with sender and receiver
      messages_data: [],

    }
  },
  methods: {
    async SelectUser(user) {
      this.selected_user = user
      this.messages_data = []

      const token = localStorage.getItem('token')

      const response = await fetch(API_URL + '/user/history/' + user.id, {
        method: "GET",
        headers: {
          "Content-Type": "application/json",
          "Authorization": "Bearer " + token
        }
      })

      const data = await response.json()

      if (response.ok) {
        this.messages_data = data.messages
        this.scrollToBottom()
      } else {
        console.log(data.message)
      }
    },

    // Mobile: go from the chat back to the chat list
    goBack() {
      this.selected_user = null
      this.messages_data = []
    },

    scrollToBottom() {
      this.$nextTick(() => {
        const el = this.$refs.messagesArea
        if (el) el.scrollTop = el.scrollHeight
      })
    },

    async search() { // used for searching a user
      if (!this.search_query.trim()) {
        this.users_data = []
        this.had_searched = false
        return
      }
      this.had_searched = true
      const token = localStorage.getItem('token')
      const response = await fetch(`${API_URL}/search/users?q=${this.search_query}`, {
        method: "GET",
        headers: {
          'Content-Type': 'application/json',
          "Authorization": "Bearer " + token
        }
      });
      const data = await response.json()
      if (response.ok) {
        this.users_data = data.users_data || []
      } else {
        console.log(data.message)
      }
    },

    sendMessage() { // sending message to the user
      if (!this.message.trim() || !this.selected_user) {
        return
      }

      socket.emit('send_message', {
        receiver_id: this.selected_user.id,
        message: this.message
      })

      this.message = ''
    },

    handleNewMessage(data) {
      if (this.selected_user && (data.sender_id === this.selected_user.id || data.receiver_id === this.selected_user.id)) {
        this.messages_data.push(data)
        this.scrollToBottom()
      }
    },

    auth() { // for authentication
      const token = localStorage.getItem('token')
      const email = localStorage.getItem('email')
      if (token && email) {
        this.initial_name = email.charAt(0)
        return true
      } else {
        this.$router.push('/login')
        return false
      }
    },

    logout() { // logout
      socket.disconnect()
      localStorage.removeItem('token')
      localStorage.removeItem('email')
      this.$router.push('/login')
    }

  },
  beforeUnmount() {
    socket.disconnect();
  },
  mounted() {
    if (this.auth()) {
      socket.auth = {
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
  height: 100dvh; /* fixes the mobile browser address-bar jump */
  width: 100%;
  display: flex;
  overflow: hidden;
  background: #f7f7f5;
  color: #171717;
  font-family: 'DM Sans', sans-serif;
}

/* ---------- SIDEBAR ---------- */

.sidebar {
  width: clamp(280px, 30vw, 390px);
  flex-shrink: 0;
  height: 100%;
  background: #fff;
  border-right: 1px solid #e9e9e6;
  display: flex;
  flex-direction: column;
}

.sidebar-header {
  height: 76px;
  min-height: 76px;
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
  gap: 12px;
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

/* only visible on mobile */
.mobile-logout {
  display: none;
}

/* ---------- SEARCH ---------- */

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

/* ---------- CHAT LIST ---------- */

.chat-list {
  flex: 1;
  overflow-y: auto;
  -webkit-overflow-scrolling: touch;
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

.chat-bottom p {
  color: #888;
  font-size: 11px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.no-users {
  padding: 24px 20px;
  text-align: center;
  color: #888;
}

.no-users h3 {
  font-size: 13px;
  font-weight: 600;
}

/* ---------- SIDEBAR FOOTER ---------- */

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

/* ---------- MAIN CHAT AREA ---------- */

.chat-area {
  flex: 1;
  min-width: 0;
  height: 100%;
  display: flex;
  flex-direction: column;
  background: #f7f7f5;
}

.chat-header {
  height: 76px;
  min-height: 76px;
  background: white;
  border-bottom: 1px solid #e9e9e6;
  padding: 0 30px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
}

.active-user {
  display: flex;
  align-items: center;
  gap: 13px;
  min-width: 0;
}

.active-user-info {
  min-width: 0;
}

.active-user-info h3 {
  font-size: 14px;
  font-weight: 700;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

/* only visible on mobile */
.back-button {
  display: none;
  width: 36px;
  height: 36px;
  min-width: 36px;
  border: none;
  background: transparent;
  color: #171717;
  font-size: 32px;
  line-height: 1;
  cursor: pointer;
  align-items: center;
  justify-content: center;
}

.chat-header-actions {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-shrink: 0;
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
  white-space: nowrap;
}

.call-button:hover {
  background: #f1f1ee;
}

/* ---------- MESSAGES ---------- */

.messages-area {
  flex: 1;
  overflow-y: auto;
  -webkit-overflow-scrolling: touch;
  padding: 35px 7%;
  display: flex;
  flex-direction: column;
  gap: 17px;
}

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

/* ---------- MESSAGE COMPOSER ---------- */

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
  min-width: 0;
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

.send-button {
  width: 40px;
  height: 40px;
  min-width: 40px;
  border-radius: 50%;
  cursor: pointer;
  display: flex;
  justify-content: center;
  align-items: center;
  border: none;
  background: #171717;
  color: white;
  font-size: 20px;
  transition: 0.2s;
}

.send-button:hover {
  background: #444;
}

/* ---------- EMPTY STATE ---------- */

.empty-state {
  flex: 1;
  min-width: 0;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #f7f7f5;
  text-align: center;
}

.empty-logout {
  position: absolute;
  top: 20px;
  right: 25px;
}

.empty-content {
  max-width: 340px;
  padding: 25px;
}

.empty-icon {
  font-size: 42px;
  color: #aaa;
  margin-bottom: 20px;
}

.empty-content h2 {
  font-size: 21px;
  font-weight: 700;
  color: #171717;
  margin-bottom: 10px;
}

.empty-content p {
  font-size: 13px;
  line-height: 1.7;
  color: #999;
}

/* =========================================================
   RESPONSIVE
   ========================================================= */

/* Large tablets / small laptops */
@media (max-width: 1024px) {
  .sidebar {
    width: clamp(260px, 34vw, 340px);
  }

  .chat-header {
    padding: 0 22px;
  }

  .message-composer {
    padding: 15px 22px;
  }

  .messages-area {
    padding: 30px 5%;
  }
}

/* Tablets and phones: one panel at a time */
@media (max-width: 768px) {

  .sidebar {
    width: 100%;
    border-right: none;
  }

  .chat-area {
    width: 100%;
  }

  /* No chat selected: show the list, hide the empty state */
  .empty-state {
    display: none;
  }

  /* Chat selected: show the chat, hide the list */
  .dashboard.chat-open .sidebar {
    display: none;
  }

  .mobile-logout {
    display: inline-block;
  }

  .back-button {
    display: flex;
  }

  .sidebar-header,
  .chat-header {
    height: 64px;
    min-height: 64px;
    padding: 0 14px;
  }

  .active-user {
    gap: 8px;
  }

  .chat-avatar {
    width: 40px;
    height: 40px;
    min-width: 40px;
    font-size: 14px;
  }

  .chat-item {
    padding: 14px 16px;
  }

  .search-container {
    padding: 14px 14px 10px;
  }

  /* 16px stops iOS Safari zooming in when an input is focused */
  .search-container input,
  .message-composer input {
    font-size: 16px;
  }

  .messages-area {
    padding: 20px 14px;
    gap: 12px;
  }

  .message {
    max-width: 82%;
    font-size: 14px;
  }

  .message-time {
    font-size: 10px;
  }

  .message-composer {
    min-height: 68px;
    padding: 10px 14px;
    padding-bottom: calc(10px + env(safe-area-inset-bottom, 0px));
    gap: 10px;
  }

  .message-composer input {
    height: 44px;
  }

  .chat-top h3 {
    font-size: 14px;
  }

  .chat-bottom p {
    font-size: 12px;
  }
}

/* Small phones: drop the buttons that do nothing yet */
@media (max-width: 480px) {
  .call-extra {
    display: none;
  }

  .logo {
    font-size: 24px;
  }

  .message {
    max-width: 88%;
  }
}

/* Phones in landscape: keep the header short so messages have room */
@media (max-height: 480px) and (orientation: landscape) {
  .sidebar-header,
  .chat-header {
    height: 52px;
    min-height: 52px;
  }

  .message-composer {
    min-height: 56px;
    padding-top: 6px;
    padding-bottom: 6px;
  }

  .message-composer input {
    height: 38px;
  }
}
</style>
