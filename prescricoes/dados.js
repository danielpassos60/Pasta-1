/*
 * RECEITUÁRIOS – VERSÃO SIMPLES
 * Edite aqui e rode:  node gerar_pdf.js
 * Campos do profissional em branco ("") saem como linhas para preencher.
 * Doses para ADULTOS – validar conforme a avaliação clínica.
 */

const profissional = {
  nome: '',       // ex.: 'Dr(a). Nome Sobrenome'
  cro: '',        // ex.: 'CRO-MS 00000'
  telefone: '',
  endereco: '',
  cidade: '',
};

// Avisos de duas vias (aparecem no topo da página)
const avisos = {
  antimicrobiano: 'RECEITA DE ANTIMICROBIANO – EM DUAS VIAS · 2ª via: farmácia · 1ª via: paciente · válida por 10 dias',
};

// Blocos reutilizados
const dipirona = {
  nome: 'Dipirona 1 g',
  qtd: '12 comprimidos',
  texto: 'Tomar 1 (um) comprimido por via oral, a cada 6 (seis) horas, por 3 dias.',
};
const dexametasona = {
  nome: 'Dexametasona 4 mg',
  qtd: '2 comprimidos',
  texto: 'Tomar 2 (dois) comprimidos por via oral, em dose única, 1 hora antes do procedimento.',
};
const amoxicilina7d = {
  nome: 'Amoxicilina 500 mg',
  qtd: '21 cápsulas',
  texto: 'Tomar 1 (uma) cápsula por via oral, a cada 8 (oito) horas, por 7 dias.',
};
const clorexidina = {
  nome: 'Digluconato de clorexidina 0,12% – solução para uso oral',
  qtd: '1 frasco (250 mL)',
  texto: 'Utilizar para BANHAR A REGIÃO operada, conforme orientação do cirurgião-dentista. Aplicar 15 mL sobre a região, por 1 minuto, 2 vezes ao dia, por 7 dias, a partir de 24 horas após a cirurgia. Não ingerir.',
};

const modelos = [
  {
    id: '01', titulo: 'Prescrição completa', aviso: 'antimicrobiano',
    oral: [dipirona, Object.assign({}, amoxicilina7d, { obs: 'somente se indicado' }), dexametasona],
    local: [clorexidina],
    tramadol: 'Tramadol 50 mg – 9 cápsulas – 1 cápsula a cada 8 horas, se dor intensa, por até 3 dias: prescrever SOMENTE na Receita de Controle Especial (formulário oficial da Anvisa), em duas vias – 1ª via: farmácia · 2ª via: paciente · válida por 30 dias.',
  },
  {
    id: '02', titulo: 'Analgésico e anti-inflamatório',
    oral: [dipirona, Object.assign({}, dexametasona, { obs: 'somente se indicado' })],
    local: [clorexidina],
  },
  {
    id: '03', titulo: 'Com antibiótico', aviso: 'antimicrobiano',
    oral: [
      {
        nome: 'Amoxicilina 500 mg', obs: 'marcar uma opção',
        opcoes: [
          { r: 'Profilaxia', t: 'Tomar 4 (quatro) cápsulas, em dose única, 1 hora antes do procedimento.', q: '4 cápsulas' },
          { r: 'Tratamento', t: 'Tomar 1 (uma) cápsula, a cada 8 (oito) horas, por 7 dias.', q: '21 cápsulas' },
        ],
      },
      dipirona,
    ],
    local: [clorexidina],
  },
  {
    id: '04', titulo: 'Alérgico à amoxicilina', aviso: 'antimicrobiano',
    dica: 'Sem amoxicilina. Escolher UMA opção conforme o tipo de reação alérgica.',
    oral: [
      {
        nome: 'Cefalexina 500 mg', obs: 'se a alergia NÃO foi anafilaxia, urticária, angioedema ou reação grave',
        opcoes: [
          { r: 'Profilaxia', t: 'Tomar 4 (quatro) cápsulas, em dose única, 1 hora antes do procedimento.', q: '4 cápsulas' },
          { r: 'Tratamento', t: 'Tomar 1 (uma) cápsula, a cada 6 (seis) horas, por 7 dias.', q: '28 cápsulas' },
        ],
      },
      {
        nome: 'Azitromicina 500 mg', obs: 'se houve anafilaxia ou reação grave',
        opcoes: [
          { r: 'Profilaxia', t: 'Tomar 1 (um) comprimido, em dose única, 1 hora antes do procedimento.', q: '1 comprimido' },
          { r: 'Tratamento', t: 'Tomar 1 (um) comprimido, 1 vez ao dia, por 3 dias.', q: '3 comprimidos' },
        ],
      },
    ],
    local: [clorexidina],
    rodapeDica: 'Clindamicina apenas como exceção (risco de colite por C. difficile).',
  },
  {
    id: '05', titulo: 'Exodontia simples',
    oral: [{ nome: 'Dipirona 1 g', qtd: '8 comprimidos', texto: 'Tomar 1 (um) comprimido por via oral, a cada 6 (seis) horas, se houver dor, por até 2 dias.' }],
    local: [clorexidina],
  },
  {
    id: '06', titulo: 'Exodontia cirúrgica · sisos',
    oral: [dexametasona, dipirona],
    local: [clorexidina],
    rodapeDica: 'Antibiótico somente se houver indicação clínica – usar o Modelo 03 (ou 04, se alérgico).',
  },
  {
    id: '07', titulo: 'Sem tramadol · sem opioides',
    oral: [
      dipirona,
      { nome: 'Ibuprofeno 400 mg', qtd: '9 comprimidos', obs: 'se não houver contraindicação', texto: 'Tomar 1 (um) comprimido por via oral, a cada 8 (oito) horas, após as refeições, por 3 dias.' },
    ],
    local: [clorexidina],
    rodapeDica: 'Se dipirona contraindicada: paracetamol 750 mg, 1 comprimido a cada 6 horas, por 3 dias (12 comprimidos).',
  },
  {
    id: '08', titulo: 'Personalizável',
    livres: 3,
    local: [clorexidina],
    linhasOrientacao: 2,
  },
];

module.exports = { profissional, avisos, modelos };
