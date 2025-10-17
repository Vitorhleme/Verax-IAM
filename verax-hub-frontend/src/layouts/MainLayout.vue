<template>
  <q-layout view="lHh LpR fFf" class="bg-dark-theme text-white">
    <q-drawer
      v-model="leftDrawerOpen"
      show-if-above
      :width="260"
      class="bg-dark-drawer"
    >
      <q-scroll-area class="fit">
        <div class="sidebar-header q-pa-md text-center">
          <div class="logo">Verax</div>
        </div>

        <q-list padding>
          <q-item clickable v-ripple :active="true" class="nav-item active-item">
            <q-item-section avatar>
              <q-icon name="o_dashboard" />
            </q-item-section>
            <q-item-section>
              Hub
            </q-item-section>
          </q-item>

          <q-item clickable v-ripple class="nav-item">
            <q-item-section avatar>
              <q-icon name="o_directions_car" />
            </q-item-section>
            <q-item-section>
              TruCar
            </q-item-section>
          </q-item>

          <q-item clickable v-ripple class="nav-item">
            <q-item-section avatar>
              <q-icon name="o_contacts" />
            </q-item-section>
            <q-item-section class="flex items-center no-wrap">
              CRM <q-badge color="orange" class="q-ml-sm">Breve</q-badge>
            </q-item-section>
          </q-item>

           <q-item clickable v-ripple class="nav-item">
            <q-item-section avatar>
              <q-icon name="o_groups" />
            </q-item-section>
            <q-item-section class="flex items-center no-wrap">
              RH <q-badge color="orange" class="q-ml-sm">Breve</q-badge>
            </q-item-section>
          </q-item>
        </q-list>
      </q-scroll-area>

       <div class="absolute-bottom q-pa-sm" style="border-top: 1px solid #2d2d4a;">
        <q-item>
          <q-item-section avatar>
            <q-avatar size="40px">
              <img src="https://i.pravatar.cc/150?u=a042581f4e29026704d">
            </q-avatar>
          </q-item-section>
          <q-item-section>
            <q-item-label>{{ authStore.user?.full_name }}</q-item-label>
            <q-item-label caption class="text-grey-6">{{ authStore.user?.organization.name }}</q-item-label>
          </q-item-section>
        </q-item>
      </div>
    </q-drawer>

    <q-header class="bg-dark-header q-py-sm">
      <q-toolbar>
        <q-btn
          flat
          dense
          round
          icon="menu"
          aria-label="Menu"
          @click="toggleLeftDrawer"
        />

        <q-toolbar-title>
          Dashboard Geral
        </q-toolbar-title>

        <q-space />

        <div class="q-gutter-sm row items-center no-wrap">
          <q-btn round dense flat icon="o_notifications">
            <q-badge color="orange" floating transparent>
              4
            </q-badge>
          </q-btn>
          <q-btn round flat @click="authStore.logout()">
            <q-avatar size="26px">
              <q-icon name="o_logout" />
            </q-avatar>
            <q-tooltip>Sair</q-tooltip>
          </q-btn>
        </div>
      </q-toolbar>
    </q-header>

    <q-page-container>
      <router-view />
    </q-page-container>
  </q-layout>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { useAuthStore } from 'src/stores/auth-store';

const leftDrawerOpen = ref(false);
const authStore = useAuthStore();

function toggleLeftDrawer() {
  leftDrawerOpen.value = !leftDrawerOpen.value;
}
</script>

<style lang="scss" scoped>
// Cores e Estilos do nosso Protótipo
.bg-dark-theme {
  background-color: #12121c;
}
.bg-dark-drawer {
  background-color: #1e1e2f;
  border-right: 1px solid #2d2d4a;
}
.bg-dark-header {
  background-color: #1e1e2f;
  border-bottom: 1px solid #2d2d4a;
}
.sidebar-header .logo {
  font-size: 2.5rem;
  background: linear-gradient(45deg, #8e44ad, #2980b9);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  font-weight: 700;
}
.nav-item {
  color: #bdc3c7;
  &.active-item, &:hover {
    color: white;
    background: #8e44ad;
  }
  .q-item__section--avatar {
    min-width: 40px;
  }
}
</style>