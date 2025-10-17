// src/boot/axios.ts
import { boot } from 'quasar/wrappers';
import axios from 'axios';
import type { AxiosInstance } from 'axios';
import { useAuthStore } from 'src/stores/auth-store';

declare module '@vue/runtime-core' {
  interface ComponentCustomProperties {
    $axios: AxiosInstance;
    $api: AxiosInstance;
  }
}

const api = axios.create({ baseURL: '/' });

export default boot(({ app, store }) => {
  // --- LÓGICA DE AUTENTICAÇÃO CENTRALIZADA ---

  // 1. Tenta pegar o token do localStorage ao iniciar
  const token = localStorage.getItem('token');
  if (token) {
    // Se encontrar, aplica-o como cabeçalho padrão
    api.defaults.headers.common['Authorization'] = `Bearer ${token}`;
  }

  // 2. Adiciona um interceptor de resposta
  api.interceptors.response.use(
    (response) => response, // Se a resposta for sucesso, apenas continue
    (error) => {
      // Se a resposta for um erro
      if (error.response && error.response.status === 401) {
        // Se o erro for 401 (Não Autorizado), significa que o token é inválido ou expirou
        const authStore = useAuthStore(store);
        // Chama a ação de logout da store para limpar o estado e redirecionar
        authStore.logout();
      }
      // Rejeita a promessa para que o erro possa ser tratado onde a chamada foi feita
      return Promise.reject(error);
    }
  );

  // ---------------------------------------------

  app.config.globalProperties.$axios = axios;
  app.config.globalProperties.$api = api;
});

export { api };