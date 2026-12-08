/*
 * DADOS DO MANUAL DE PRESCRIÇÕES ODONTOLÓGICAS
 * ------------------------------------------------------------------
 * Edite este arquivo para atualizar a identificação profissional,
 * os medicamentos, as posologias e as notas. Depois rode:
 *
 *     node gerar_pdf.js
 *
 * Campos do profissional deixados em branco ("") saem como linhas
 * para preenchimento manual.
 *
 * Doses para ADULTOS. Todo esquema deve ser validado pelo
 * cirurgião-dentista conforme a avaliação clínica de cada paciente.
 */

const profissional = {
  nome: '',        // ex.: 'Dr(a). Nome Sobrenome'
  cro: '',         // ex.: 'CRO-SP 00000'
  endereco: '',
  telefone: '',
  cidade: '',
};

// Tipos de receituário (cores e textos dos selos)
const tipos = {
  simples: {
    selo: 'Receita simples',
    classe: 'simples',
  },
  antimicrobiano: {
    selo: 'Antimicrobiano · 2 vias',
    classe: 'antimicrobiano',
    aviso: 'RECEITA DE ANTIMICROBIANO – EM DUAS VIAS',
    vias: '2ª via: retenção da farmácia · 1ª via: devolvida ao paciente',
    validade: 'Validade: 10 dias · RDC 471/2021, RDC 973/2025 e IN 360/2025',
  },
  rce: {
    selo: 'Controle especial · 2 vias',
    classe: 'rce',
  },
};

// Blocos reutilizados ------------------------------------------------

const clorexidina = {
  nome: 'Digluconato de clorexidina 0,12%',
  apresentacao: 'solução para uso oral',
  destaque: 'Utilizar para BANHAR A REGIÃO operada, conforme orientação do cirurgião-dentista.',
  posologia: 'Aplicar 15 mL sobre a região operada, mantendo a solução em contato por 1 minuto, 2 vezes ao dia (a cada 12 horas), por 7 dias, iniciando 24 horas após a cirurgia. Não ingerir.',
  meta: ['Uso local', '12/12 h', '7 dias'],
  quantidade: '1 frasco de 250 mL',
  extenso: '(um frasco)',
};

const dipirona3d = {
  nome: 'Dipirona monoidratada 1 g',
  apresentacao: 'comprimido',
  posologia: 'Tomar 1 comprimido por via oral a cada 6 horas, por 3 dias. Não exceder 4 comprimidos (4 g) em 24 horas.',
  meta: ['Via oral', '6/6 h', '3 dias'],
  quantidade: '12 comprimidos',
  extenso: '(doze)',
};

const dexaPre = {
  nome: 'Dexametasona 4 mg',
  apresentacao: 'comprimido',
  posologia: 'Tomar 2 comprimidos (8 mg) por via oral, em dose única, 1 hora antes do procedimento.',
  meta: ['Via oral', 'Dose única'],
  quantidade: '2 comprimidos',
  extenso: '(dois)',
};

// Modelos -------------------------------------------------------------

const modelos = [
  {
    id: '01',
    titulo: 'Prescrição Completa',
    subtitulo: 'Cirurgias com dor intensa prevista · protocolo de rotina',
    tipo: 'antimicrobiano',
    seloExtra: 'rce',
    avisoExtra: {
      titulo: 'RECEITA DE CONTROLE ESPECIAL – EM DUAS VIAS',
      vias: 'Tramadol · 1ª via: retenção da farmácia · 2ª via: paciente',
      validade: 'Validade: 30 dias · Portaria 344/1998 e RDC 1.000/2025',
    },
    sexo: true,
    secoes: [
      {
        via: 'Uso oral',
        itens: [
          dipirona3d,
          {
            nome: 'Amoxicilina 500 mg',
            apresentacao: 'cápsula',
            condicao: 'Somente com indicação clínica',
            posologia: 'Tomar 1 cápsula por via oral a cada 8 horas, por 7 dias. Reavaliar o paciente em 48 a 72 horas.',
            meta: ['Via oral', '8/8 h', '7 dias'],
            quantidade: '21 cápsulas',
            extenso: '(vinte e uma)',
          },
          dexaPre,
        ],
      },
      { via: 'Uso local – cavidade bucal', itens: [clorexidina] },
    ],
    controlado: {
      titulo: 'Tramadol – somente no formulário oficial de Receita de Controle Especial',
      texto: 'Não prescrever nesta folha. Transcrever no modelo oficial vigente da Anvisa (RDC 1.000/2025), que exige, entre outros: emitente com CRO/UF; nome, endereço e CPF do paciente; identificação do comprador e do fornecedor.',
      item: {
        nome: 'Cloridrato de tramadol 50 mg',
        apresentacao: 'cápsula',
        posologia: 'Tomar 1 cápsula por via oral a cada 8 horas, somente se a dor intensa não for controlada pela dipirona, por no máximo 3 dias.',
        quantidade: '9 cápsulas',
        extenso: '(nove)',
      },
    },
    notas: [
      'Tramadol: evitar com ISRS, IMAO e tricíclicos, em epilepsia, gestação e lactação; acima de 75 anos, máx. 300 mg/dia. Corticoide: cautela em diabetes descompensado.',
      'Amoxicilina não é rotina para toda exodontia: sem infecção ou risco definido, riscar o item (ver Modelos 03 e 06).',
    ],
  },

  {
    id: '02',
    titulo: 'Analgésico e Anti-inflamatório',
    subtitulo: 'Alternativa sem tramadol · dipirona e corticoide quando indicado',
    tipo: 'simples',
    secoes: [
      {
        via: 'Uso oral',
        itens: [
          dipirona3d,
          Object.assign({}, dexaPre, { condicao: 'Somente quando clinicamente indicado' }),
        ],
      },
      { via: 'Uso local – cavidade bucal', itens: [clorexidina] },
    ],
    notas: [
      'Corticoide não é obrigatório para todo paciente: indicado quando se prevê edema importante (osteotomia, tempo cirúrgico prolongado). Riscar o item quando não indicado.',
      'Dipirona: contraindicada em alergia a pirazolonas, história de agranulocitose e no 1º e 3º trimestres da gestação.',
    ],
  },

  {
    id: '03',
    titulo: 'Prescrição com Antibiótico',
    subtitulo: 'Amoxicilina · escolher profilaxia OU tratamento – nunca os dois',
    tipo: 'antimicrobiano',
    sexo: true,
    secoes: [
      {
        via: 'Uso oral',
        itens: [
          {
            nome: 'Amoxicilina 500 mg',
            apresentacao: 'cápsula',
            escolha: 'Marcar uma única finalidade e riscar a outra',
            variantes: [
              {
                rotulo: 'Profilaxia',
                texto: 'Tomar 4 cápsulas (2 g) por via oral, em dose única, 30 a 60 minutos antes do procedimento.',
                quantidade: '4 cápsulas',
                extenso: '(quatro)',
              },
              {
                rotulo: 'Tratamento de infecção',
                texto: 'Tomar 1 cápsula por via oral a cada 8 horas, por 7 dias. Reavaliar em 48 a 72 horas.',
                quantidade: '21 cápsulas',
                extenso: '(vinte e uma)',
              },
            ],
          },
          dipirona3d,
        ],
      },
      { via: 'Uso local – cavidade bucal', itens: [clorexidina] },
    ],
    notas: [
      'Profilaxia: pacientes de alto risco para endocardite infecciosa (AHA 2021), imunossuprimidos e casos selecionados de cirurgia de terceiros molares.',
      'Tratamento: infecção estabelecida com sinais de disseminação (febre, linfadenopatia, celulite, trismo). Priorizar drenagem e remoção da causa.',
      'Insuficiência renal grave (ClCr < 30 mL/min): ajustar o intervalo da amoxicilina.',
    ],
  },

  {
    id: '04',
    titulo: 'Paciente Alérgico à Amoxicilina',
    subtitulo: 'Sem amoxicilina · escolha conforme o tipo de reação alérgica e a avaliação clínica',
    tipo: 'antimicrobiano',
    sexo: true,
    secoes: [
      {
        via: 'Uso oral',
        itens: [
          {
            opcao: 'A',
            nome: 'Cefalexina 500 mg',
            apresentacao: 'cápsula',
            condicao: 'Só se a reação NÃO foi anafilaxia, urticária, angioedema ou reação tardia grave',
            escolha: 'Marcar uma única opção (A, B ou C) e uma única finalidade',
            variantes: [
              { rotulo: 'Profilaxia', texto: 'Tomar 4 cápsulas (2 g) por via oral, em dose única, 30 a 60 minutos antes do procedimento.', quantidade: '4 cápsulas', extenso: '(quatro)' },
              { rotulo: 'Tratamento', texto: 'Tomar 1 cápsula por via oral a cada 6 horas, por 7 dias.', quantidade: '28 cápsulas', extenso: '(vinte e oito)' },
            ],
          },
          {
            opcao: 'B',
            nome: 'Azitromicina 500 mg',
            apresentacao: 'comprimido',
            condicao: 'Reação imediata ou grave a betalactâmicos (incluindo anafilaxia)',
            variantes: [
              { rotulo: 'Profilaxia', texto: 'Tomar 1 comprimido (500 mg) por via oral, em dose única, 30 a 60 minutos antes do procedimento.', quantidade: '1 comprimido', extenso: '(um)' },
              { rotulo: 'Tratamento', texto: 'Tomar 1 comprimido por via oral, 1 vez ao dia, por 3 dias.', quantidade: '3 comprimidos', extenso: '(três)' },
            ],
          },
          {
            opcao: 'C',
            nome: 'Clindamicina 300 mg',
            apresentacao: 'cápsula',
            condicao: 'Exceção – apenas tratamento, quando A e B não forem possíveis',
            variantes: [
              { rotulo: 'Tratamento', texto: 'Tomar 1 cápsula por via oral a cada 6 horas, por 7 dias. Suspender e procurar atendimento se houver diarreia.', quantidade: '28 cápsulas', extenso: '(vinte e oito)' },
            ],
          },
        ],
      },
      { via: 'Uso local – cavidade bucal', itens: [clorexidina] },
    ],
    notas: [
      'Clindamicina: maior risco de colite por Clostridioides difficile; deixou de ser recomendada para profilaxia (AHA 2021). Não usar como primeira escolha.',
      'Azitromicina: risco de prolongamento do intervalo QT; atenção a antiarrítmicos, e a interações com varfarina e estatinas.',
      'Reação tardia grave (Stevens-Johnson, NET, DRESS): evitar todos os betalactâmicos, inclusive cefalosporinas.',
    ],
  },

  {
    id: '05',
    titulo: 'Exodontia Simples',
    subtitulo: 'Baixa complexidade · analgesia e cuidados locais · sem antibiótico',
    tipo: 'simples',
    secoes: [
      {
        via: 'Uso oral',
        itens: [
          {
            nome: 'Dipirona monoidratada 1 g',
            apresentacao: 'comprimido',
            posologia: 'Tomar 1 comprimido por via oral a cada 6 horas, se houver dor, por até 2 dias. Não exceder 4 comprimidos (4 g) em 24 horas.',
            meta: ['Via oral', '6/6 h', 'Até 2 dias'],
            quantidade: '8 comprimidos',
            extenso: '(oito)',
          },
        ],
      },
      { via: 'Uso local – cavidade bucal', itens: [Object.assign({}, clorexidina, { condicao: 'Quando indicada' })] },
    ],
    orientacoes: [
      'Manter a gaze sob pressão por 30 minutos.',
      'Compressas frias no rosto nas primeiras 24 horas (20 minutos, com intervalos).',
      'Alimentação fria e pastosa no primeiro dia; não usar canudo.',
      'Não fumar e evitar esforço físico por 48 horas.',
    ],
    notas: [
      'Exodontia simples, sem infecção, em paciente saudável: antibiótico não é indicado.',
      'Se dipirona contraindicada: paracetamol 750 mg a cada 6 horas (máximo 3 g/dia; ajustar em hepatopatia e etilismo).',
    ],
  },

  {
    id: '06',
    titulo: 'Exodontia Cirúrgica · Sisos',
    subtitulo: 'Terceiros molares e cirurgias de maior complexidade',
    tipo: 'simples',
    secoes: [
      {
        via: 'Uso oral',
        itens: [dexaPre, dipirona3d],
      },
      { via: 'Uso local – cavidade bucal', itens: [clorexidina] },
    ],
    alerta: 'Antibiótico somente quando houver indicação clínica – a complexidade cirúrgica, isoladamente, não é indicação. Se indicado, emitir separadamente o Modelo 03 (ou o 04, se alérgico), em duas vias.',
    orientacoes: [
      'Compressas frias nas primeiras 48 horas; cabeceira elevada para dormir.',
      'Dieta fria, líquida e pastosa nos primeiros dias; não usar canudo.',
      'Não fumar; evitar esforço físico por 72 horas.',
      'Retorno para revisão e remoção de sutura conforme agendado.',
    ],
    notas: [
      'Dor intensa prevista e sem contraindicação a opioide: usar o Modelo 01 (tramadol em formulário de controle especial).',
      'Ajustar corticoide em diabéticos; evitar associar AINE e corticoide sem necessidade (risco gastrointestinal).',
    ],
  },

  {
    id: '07',
    titulo: 'Sem Tramadol · Sem Opioides',
    subtitulo: 'Para quem não pode utilizar tramadol ou outros opioides',
    tipo: 'simples',
    secoes: [
      {
        via: 'Uso oral',
        itens: [
          {
            nome: 'Analgésico',
            apresentacao: 'marcar uma opção',
            escolha: 'Escolher um analgésico e riscar o outro',
            variantes: [
              { rotulo: 'Dipirona 1 g – comprimido', texto: 'Tomar 1 comprimido por via oral a cada 6 horas, por 3 dias (máx. 4 g/dia).', quantidade: '12 comprimidos', extenso: '(doze)' },
              { rotulo: 'Paracetamol 750 mg – comprimido', texto: 'Tomar 1 comprimido por via oral a cada 6 horas, por 3 dias (máx. 3 g/dia).', quantidade: '12 comprimidos', extenso: '(doze)' },
            ],
          },
          {
            nome: 'Ibuprofeno 400 mg',
            apresentacao: 'comprimido',
            condicao: 'Somente se não houver contraindicação a anti-inflamatório não esteroidal',
            posologia: 'Tomar 1 comprimido por via oral a cada 8 horas, após as refeições, por 3 dias.',
            meta: ['Via oral', '8/8 h', '3 dias'],
            quantidade: '9 comprimidos',
            extenso: '(nove)',
          },
        ],
      },
      { via: 'Uso local – cavidade bucal', itens: [Object.assign({}, clorexidina, { condicao: 'Quando indicada' })] },
    ],
    notas: [
      'Motivos comuns para evitar tramadol: uso de ISRS/IMAO/tricíclicos, epilepsia, gestação, lactação, insuficiência respiratória, dependência química.',
      'Ibuprofeno: evitar em úlcera péptica, doença renal, anticoagulados, asma sensível a AINE, insuficiência cardíaca e a partir da 20ª semana de gestação.',
      'Associação ibuprofeno + paracetamol tem boa evidência em cirurgia de terceiros molares.',
    ],
  },

  {
    id: '08',
    titulo: 'Prescrição Personalizável',
    subtitulo: 'Receituário coringa · preencher conforme o caso',
    tipo: 'simples',
    livre: true,
    secoes: [
      {
        via: 'Uso oral',
        itens: [
          { livre: 'Analgésico' },
          { livre: 'Anti-inflamatório' },
          { livre: 'Antibiótico (se necessário)', aviso: 'Se houver antibiótico, emitir em duas vias (receita de antimicrobiano)' },
        ],
      },
      { via: 'Uso local – cavidade bucal', itens: [Object.assign({}, clorexidina, { rotuloLivre: 'Antisséptico local' })] },
    ],
    orientacoesLivres: 3,
    notas: [
      'Para cada medicamento: princípio ativo, concentração, forma farmacêutica, via, dose, intervalo, duração e quantidade total.',
      'Medicamento controlado (ex.: tramadol) nunca nesta folha: usar o formulário oficial de Receita de Controle Especial.',
    ],
  },
];

module.exports = { profissional, tipos, modelos };
