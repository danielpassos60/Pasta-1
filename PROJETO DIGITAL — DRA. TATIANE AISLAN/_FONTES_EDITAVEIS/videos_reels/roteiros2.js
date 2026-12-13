// Versão 2: cenas com galerias de imagens explicativas (Wikimedia Commons, licença livre)
const fs = require('fs'); const path = require('path');
const { carregarPalavras, ancora, FACETA } = require('./motor');
const META = () => { try { return JSON.parse(fs.readFileSync(path.join(__dirname, 'cand/meta.json'), 'utf8')); } catch { return {}; } };
const tem = (k) => fs.existsSync(path.join(__dirname, 'cand', k + '.jpg')) && !!META()[k];
const cred = (k) => { const m = META()[k]; if (!m) return ''; const a = (m.autor || '').replace(/No machine-readable author provided\..*/, 'autor não identificado').slice(0, 38); return `${a} · ${m.licenca} · Wikimedia Commons`; };
const S = (img, at, label, o = {}, ...alt) => { for (const k of [img, ...alt]) if (tem(k)) return { img: k, at, label, cred: cred(k), ...o }; return null; };
const F = (foto, at, label, o = {}) => ({ foto, at, label, ...o });
const RX = { fit: 'contain', bg: '#101418' };
function galeria(base, slides, fallback) {
  const sl = slides.filter(Boolean);
  if (!sl.length) return fallback;
  sl[0] = { ...sl[0], at: base.s }; return { tipo: 'galeria', ...base, slides: sl };
}

function facetas() {
  const w = carregarPalavras('1_facetas'); const a = ancora(w); const dur = w[w.length - 1].e + 1.6;
  const T = { ola: a('Olá'), oque: a('A faceta em resina é'), util: a('Ela é utilizada'), ajuda: a('Ela pode ajudar'), atencao: a('Mas atenção'), cuidado: a('E a faceta pede'), obj: a('O meu objetivo'), cta: a('Me chama') };
  const scenes = [
    { tipo: 'abertura', tom: 'escuro', s: 0, e: T.ola, raw: FACETA, il: 'x', kicker: 'Facetas em resina', titulo: 'O que é uma faceta em resina?', tsize: 80 },
    { tipo: 'perfil', s: T.ola, e: T.oque, foto: 'mesa', pos: '50% 22%' },
    galeria({ tom: 'escuro', s: T.oque, e: T.util, kicker: 'O que é', titulo: 'Camada fina de resina' }, [
      S('f_composite_veneer', 0, 'Uma camada fina de resina na frente do dente'),
      S('f_crowns_veneer', a('parte da frente'), 'A faceta (3) cobre só a frente; a coroa (1 e 2) envolve o dente todo', { fit: 'contain', bg: '#000' })],
      { tipo: 'lista', tom: 'claro', s: T.oque, e: T.util, raw: FACETA, il: 'x', kicker: 'O que é', titulo: 'Camada fina de resina', itens: [{ txt: 'Na parte da frente do dente', at: a('parte da frente') }] }),
    { tipo: 'lista', tom: 'claro', s: T.util, e: T.ajuda, raw: FACETA, il: 'x', kicker: 'Para que serve', titulo: 'Melhorar o sorriso', itens: [
      { txt: 'Forma · cor · harmonia', at: a('forma') }, { txt: 'Feita no consultório', at: a('consultório') }] },
    galeria({ tom: 'escuro', s: T.ajuda, e: T.atencao, kicker: 'Pode ajudar em', titulo: 'Manchas, fraturas e espaços', tsize: 46 }, [
      S('f_staining', 0, 'Manchas nos dentes', { fit: 'contain' }),
      S('f_bonded_edge', a('pequenas fraturas'), 'Pequenas fraturas e desgastes', { fit: 'contain' }, 'f_crowns_veneer'),
      S('f_composite_veneer', a('espacinhos'), 'Espacinhos entre os dentes', {}, 'f_staining')],
      { tipo: 'lista', tom: 'escuro', s: T.ajuda, e: T.atencao, kicker: 'Pode ajudar em', titulo: 'Quando o dente tem…', itens: [{ txt: 'Manchas', at: a('manchas'), icon: 'dot' }, { txt: 'Pequenas fraturas', at: a('pequenas fraturas'), icon: 'dot' }, { txt: 'Desgastes', at: a('desgastes'), icon: 'dot' }, { txt: 'Espacinhos entre os dentes', at: a('espacinhos'), icon: 'dot' }], gap: 150 }),
    { tipo: 'lista', tom: 'claro', s: T.atencao, e: T.cuidado, il: 'gengiva', kicker: 'Antes da estética', titulo: 'A saúde vem primeiro', tsize: 62, itens: [
      { txt: 'Cárie', at: a('cárie'), icon: 'dot' }, { txt: 'Gengiva inflamada', at: a('inflamada'), icon: 'dot' }, { txt: 'Tratamos primeiro', at: a('trata isso primeiro'), icon: 'check' }] },
    galeria({ tom: 'off', s: T.cuidado, e: T.obj, kicker: 'Cuidados com a faceta', titulo: 'Rotina que faz durar', tsize: 50 }, [
      S('c_brush', 0, 'Escovação todos os dias'),
      S('c_floss', a('fio dental'), 'Fio dental'),
      F('consultorio_scrubs', a('consultas'), 'Consultas de manutenção e polimento', { pos: '50% 25%' }),
      F('consultorio_scrubs', a('roer'), 'Evite roer unha e ranger os dentes', { pos: '50% 25%' })], null),
    { tipo: 'foto', tom: 'escuro', s: T.obj, e: T.cta, foto: 'estudio', pos: '50% 18%', ih: 700, kicker: 'Meu objetivo', titulo: 'Resultado natural, que combine com você', tsize: 54, tlinhas: 2, itens: [] },
    { tipo: 'cta', tom: 'escuro', s: T.cta, e: dur, link: a('link'), final: { txt: 'Salva este vídeo', icon: 'salvar', at: a('salva') } },
  ];
  return { nome: '1_facetas', scenes: scenes.filter(Boolean), words: w, dur };
}

function siso() {
  const w = carregarPalavras('2_siso'); const a = ancora(w); const dur = w[w.length - 1].e + 1.6;
  const T = { ola: a('Olá'), rot: a('Cirurgia de siso'), prim: a('Primeiro'), ext: a('A extração'), quem: a('E quem decide'), exame: a('Com o exame'), cta: a('Se seu siso') };
  const scenes = [
    { tipo: 'abertura', tom: 'escuro', s: 0, e: T.ola, il: 'siso', kicker: 'Dente do siso', titulo: 'Preciso tirar o siso?', extra: [{ txt: 'Pode surpreender!', at: a('surpreender') - 0.3 }] },
    { tipo: 'perfil', s: T.ola, e: T.rot, foto: 'mesa', pos: '50% 22%' },
    { tipo: 'foto', tom: 'escuro', s: T.rot, e: T.prim, foto: 'cirurgia_pb', pos: '60% 30%', ih: 760, kicker: 'Rotina', titulo: 'Cirurgia de siso faz parte do meu dia a dia', tsize: 50, tlinhas: 2, itens: [] },
    galeria({ tom: 'claro', s: T.prim, e: T.ext, kicker: 'Nem todo siso precisa sair', titulo: 'Às vezes, só acompanhar', tsize: 50 }, [
      S('s_lower_wisdom', 0, 'O siso é o terceiro molar, o último dente do fundo', { fit: 'contain', bg: '#000' }),
      S('s_lower_wisdom', a('saudável'), 'Saudável, bem posicionado e sem problemas', { fit: 'contain', bg: '#000' }),
      S('s_lower_wisdom', a('acompanhar'), 'Nesses casos, dá pra só acompanhar', { fit: 'contain', bg: '#000' })], null),
    galeria({ tom: 'escuro', s: T.ext, e: T.quem, kicker: 'Quando a extração é indicada', titulo: 'Sinais que pedem atenção', tsize: 48 }, [
      S('s_vertical_inf', 0, 'Inflamação ou infecção na gengiva ao redor', RX),
      S('s_causing_caries', a('Cárie'), 'Cárie que não dá pra tratar', RX, 's_rvg48'),
      S('s_mesio', a('prejudica'), 'Siso inclinado prejudicando o dente vizinho', RX),
      S('s_cyst', a('cistos'), 'Cistos e outras alterações', RX, 's_near_nerve')], null),
    { tipo: 'lista', tom: 'claro', s: T.quem, e: T.exame, kicker: 'Quem decide?', titulo: 'Não é…', itens: [
      { txt: 'A idade', at: a('idade'), icon: 'x' }, { txt: 'O amigo que fez', at: a('amigo'), icon: 'x' }],
      destaque: [{ txt: 'É a avaliação', at: a('avaliação'), y: 760, size: 66 }] },
    galeria({ tom: 'escuro', s: T.exame, e: T.cta, kicker: 'Avaliação', titulo: 'O caminho mais seguro pra você', tsize: 46 }, [
      S('s_medic_xray', 0, 'Exame clínico e radiografia'),
      S('s_rvg48', a('posição'), 'A radiografia mostra a posição do siso', RX),
      S('s_near_nerve', a('riscos'), 'E os riscos, como a proximidade do nervo', RX)], null),
    { tipo: 'cta', tom: 'escuro', s: T.cta, e: dur, link: a('link'), final: { txt: 'Manda pro amigo do siso', icon: 'enviar', at: a('manda') } },
  ];
  return { nome: '2_siso', scenes: scenes.filter(Boolean), words: w, dur };
}

function carie() {
  const w = carregarPalavras('3_carie'); const a = ancora(w); const dur = w[w.length - 1].e + 1.6;
  const T = { ola: a('Olá'), comeca: a('A cárie começa'), inicio: a('No começo'), prev: a('Para prevenir'), acu: a('prestar atenção'), rest: a('Quando a cárie'), cedo: a('Mas o melhor'), cta: a('Me chama') };
  const scenes = [
    { tipo: 'abertura', tom: 'escuro', s: 0, e: T.ola, il: 'carie', kicker: 'Cárie', titulo: 'Não dói = está tudo bem?', extra: [{ txt: 'Nem sempre.', at: a('Nem sempre') }] },
    { tipo: 'perfil', s: T.ola, e: T.comeca, foto: 'mesa', pos: '50% 22%' },
    galeria({ tom: 'claro', s: T.comeca, e: T.inicio, kicker: 'Como começa', titulo: 'Bactérias + açúcar = ácidos', tsize: 50 }, [
      S('c_etiology', 0, 'Bactérias da placa + açúcar + tempo', { fit: 'contain' }),
      S('c_process', a('enfraquecendo'), 'O dente vai enfraquecendo aos pouquinhos', { fit: 'contain' })],
      { tipo: 'lista', tom: 'claro', s: T.comeca, e: T.inicio, il: 'acucar', kicker: 'Como começa', itens: [{ txt: 'Bactérias da placa', at: a('bactérias') }, { txt: '+ açúcar = ácidos', at: a('ácidos') }, { txt: 'Dente enfraquece', at: a('enfraquecendo'), icon: 'x' }] }),
    { tipo: 'lista', tom: 'escuro', s: T.inicio, e: T.prev, il: 'carie', kicker: 'Primeiros sinais', itens: [
      { txt: 'Manchinha branca', at: a('manchinha'), icon: 'dot' }, { txt: 'Sem dor nenhuma', at: a('sem dor'), icon: 'dot' }, { txt: 'Pode ser controlada', at: a('controladas') }] },
    galeria({ tom: 'off', s: T.prev, e: T.acu, kicker: 'Para prevenir', titulo: 'Todos os dias', tsize: 54 }, [
      S('c_brush', 0, 'Creme dental com flúor, 2x ao dia'),
      S('c_floss', a('fio dental'), 'Fio dental')], null),
    { tipo: 'lista', tom: 'claro', s: T.acu, e: T.rest, il: 'acucar', kicker: 'Atenção ao açúcar', itens: [
      { txt: 'Ao longo do dia', at: a('ao longo do dia') }, { txt: 'Beliscos entre as refeições', at: a('beliscos'), icon: 'x' }] },
    galeria({ tom: 'escuro', s: T.rest, e: T.cedo, kicker: 'Quando já abriu um buraquinho', titulo: 'A restauração resolve', tsize: 50 }, [
      S('c_cavity', 0, 'Cárie com cavidade (buraquinho)'),
      S('c_filling_steps', a('restauração'), 'A restauração devolve forma e função', { fit: 'contain' }, 'c_cavity')],
      { tipo: 'lista', tom: 'escuro', s: T.rest, e: T.cedo, il: 'restauracao', kicker: 'Quando já abriu um buraquinho', itens: [{ txt: 'Restauração devolve forma e função', at: a('restauração') }] }),
    { tipo: 'lista', tom: 'claro', s: T.cedo, e: T.cta, il: 'avaliacao', kicker: 'O melhor', itens: [{ txt: 'Faz tempo que não vai ao dentista?', at: a('Faz tempo') }], destaque: [{ txt: 'Descubra cedo', at: a('descobrir cedo'), y: 1040 }] },
    { tipo: 'cta', tom: 'escuro', s: T.cta, e: dur, link: a('link'), final: { txt: 'Salva este vídeo', icon: 'salvar', at: a('salva') } },
  ];
  return { nome: '3_carie', scenes: scenes.filter(Boolean), words: w, dur };
}
module.exports = { facetas, siso, carie };
