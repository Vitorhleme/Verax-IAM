<template>
  <q-page padding>
    <div class="welcome-message q-mb-lg">
      <h4 class="text-weight-bold no-margin">Olá, {{ authStore.user?.full_name?.split(' ')[0] }}! 👋</h4>
      <p class="text-grey">Aqui está o resumo da sua operação hoje.</p>
    </div>

    <div class="row q-col-gutter-md q-mb-lg">
      <div class="col-12 col-sm-6 col-md-3">
        <q-card class="kpi-card text-center" flat>
          <q-card-section>
            <q-icon name="o_directions_car" size="lg" color="blue" />
            <div class="text-h6 text-weight-bolder q-mt-sm">18 / 20</div>
            <div class="text-caption text-grey">Veículos Ativos</div>
          </q-card-section>
        </q-card>
      </div>
      <div class="col-12 col-sm-6 col-md-3">
        <q-card class="kpi-card text-center" flat>
          <q-card-section>
            <q-icon name="o_attach_money" size="lg" color="green" />
            <div class="text-h6 text-weight-bolder q-mt-sm">R$ 47.850,30</div>
            <div class="text-caption text-grey">Custo Total (Mês)</div>
          </q-card-section>
        </q-card>
      </div>
      <div class="col-12 col-sm-6 col-md-3">
        <q-card class="kpi-card text-center" flat>
          <q-card-section>
            <q-icon name="o_build" size="lg" color="orange" />
            <div class="text-h6 text-weight-bolder q-mt-sm">3 Pendentes</div>
            <div class="text-caption text-grey">Manutenções</div>
          </q-card-section>
        </q-card>
      </div>
      <div class="col-12 col-sm-6 col-md-3">
         <q-card class="kpi-card text-center disabled-card" flat>
          <q-card-section>
            <q-icon name="o_contacts" size="lg" color="grey-7" />
            <div class="text-h6 text-weight-bolder q-mt-sm">Em Breve</div>
            <div class="text-caption text-grey">Novos Leads (CRM)</div>
          </q-card-section>
        </q-card>
      </div>
    </div>

    <div class="row">
      <div class="col-12">
        <q-card flat class="kpi-card">
          <q-card-section>
            <div class="text-h6">Análise de Custos</div>
            <div class="text-grey q-mt-md">Área reservada para o gráfico interativo de custos.</div>
          </q-card-section>
        </q-card>
      </div>
    </div>
  </q-page>
</template>

<script setup lang="ts">
import { useAuthStore } from 'src/stores/auth-store';
const authStore = useAuthStore();
</script>

<style lang="scss" scoped>
.kpi-card {
  background-color: #1e1e2f;
  border: 1px solid #2d2d4a;
  border-radius: 12px;
}
.disabled-card {
  opacity: 0.6;
}
</style>