// Cenas dos 3 vídeos, ancoradas nas palavras faladas pela Dra.
const fs = require('fs');
const path = require('path');
const { carregarPalavras, ancora, FACETA } = require('./motor');
const cred = (k) => { try { const c = JSON.parse(fs.readFileSync(path.join(__dirname, 'img/creditos.json'), 'utf8'))[k]; return c ? `Imagem ilustrativa: ${c.autor.slice(0, 40)} · ${c.licenca} · Wikimedia Commons` : null; } catch { return null; } };
const temImg = (k) => fs.existsSync(path.join(__dirname, 'img', k + '.jpg')) && cred(k);

function facetas() {
  const w = carregarPalavras('1_facetas'); const a = ancora(w); const dur = w[w.length - 1].e + 1.6;
  const T = { ola: a('Olá'), oque: a('A faceta em resina é'), ajuda: a('Ela pode ajudar'), atencao: a('Mas atenção'), cuidado: a('E a faceta pede'), obj: a('O meu objetivo'), cta: a('Me chama') };
  const scenes = [
    { tipo: 'abertura', tom: 'escuro', s: 0, e: T.ola, raw: FACETA, kicker: 'Facetas em resina', titulo: 'O que é uma faceta em resina?', tsize: 80 },
    { tipo: 'perfil', s: T.ola, e: T.oque, foto: 'mesa', pos: '50% 22%' },
    { tipo: 'lista', tom: 'claro', s: T.oque, e: T.ajuda, raw: FACETA, il: 'x', kicker: 'O que é', titulo: 'Camada fina de resina', itens: [
      { txt: 'Na parte da frente do dente', at: a('parte da frente') }, { txt: 'Forma · cor · harmonia', at: a('forma') }, { txt: 'Feita no consultório', at: a('consultório') }] },
    { tipo: 'lista', tom: 'escuro', s: T.ajuda, e: T.atencao, kicker: 'Pode ajudar em', titulo: 'Quando o dente tem…', itens: [
      { txt: 'Manchas', at: a('manchas'), icon: 'dot' }, { txt: 'Pequenas fraturas', at: a('pequenas fraturas'), icon: 'dot' }, { txt: 'Desgastes', at: a('desgastes'), icon: 'dot' }, { txt: 'Espacinhos entre os dentes', at: a('espacinhos'), icon: 'dot' }], gap: 150 },
    { tipo: 'lista', tom: 'claro', s: T.atencao, e: T.cuidado, il: 'gengiva', kicker: 'Antes da estética', titulo: 'A saúde vem primeiro', tsize: 62, itens: [
      { txt: 'Cárie', at: a('cárie'), icon: 'dot' }, { txt: 'Gengiva inflamada', at: a('inflamada'), icon: 'dot' }, { txt: 'Tratamos primeiro', at: a('trata isso primeiro'), icon: 'check' }] },
    { tipo: 'lista', tom: 'off', s: T.cuidado, e: T.obj, il: 'escova', kicker: 'Cuidados com a faceta', itens: [
      { txt: 'Escovação e fio dental', at: a('Escovação') }, { txt: 'Manutenção com polimento', at: a('manutenção') }, { txt: 'Evite roer unha e ranger', at: a('roer'), icon: 'x' }] },
    { tipo: 'foto', tom: 'escuro', s: T.obj, e: T.cta, foto: 'estudio', pos: '50% 18%', ih: 700, kicker: 'Meu objetivo', titulo: 'Resultado natural, que combine com você', tsize: 54, tlinhas: 2, itens: [] },
    { tipo: 'cta', tom: 'escuro', s: T.cta, e: dur, link: a('link'), final: { txt: 'Salva este vídeo', icon: 'salvar', at: a('salva') } },
  ];
  return { nome: '1_facetas', scenes, words: w, dur };
}

function siso() {
  const w = carregarPalavras('2_siso'); const a = ancora(w); const dur = w[w.length - 1].e + 1.6;
  const T = { ola: a('Olá'), rot: a('Cirurgia de siso'), prim: a('Primeiro'), ext: a('A extração'), quem: a('E quem decide'), cta: a('Se seu siso') };
  const pano = temImg('panoramica_siso');
  const scenes = [
    { tipo: 'abertura', tom: 'escuro', s: 0, e: T.ola, il: 'siso', kicker: 'Dente do siso', titulo: 'Preciso tirar o siso?', extra: [{ txt: 'Pode surpreender!', at: a('surpreender') - 0.3 }] },
    { tipo: 'perfil', s: T.ola, e: T.rot, foto: 'mesa', pos: '50% 22%' },
    { tipo: 'foto', tom: 'escuro', s: T.rot, e: T.prim, foto: 'cirurgia_pb', pos: '60% 30%', ih: 760, kicker: 'Rotina', titulo: 'Cirurgia de siso faz parte do meu dia a dia', tsize: 50, tlinhas: 2, itens: [] },
    { tipo: 'lista', tom: 'claro', s: T.prim, e: T.ext, il: 'siso', kicker: 'Nem todo siso precisa sair', itens: [
      { txt: 'Saudável e bem posicionado', at: a('saudável') }, { txt: 'Sem causar problemas', at: a('não causa') }, { txt: 'Dá pra só acompanhar', at: a('acompanhar') }] },
    pano
      ? { tipo: 'foto', tom: 'escuro', s: T.ext, e: T.quem, img: 'panoramica_siso', ih: 420, cred: cred('panoramica_siso'), kicker: 'Quando a extração é indicada', itens: [
        { txt: 'Inflamação ou infecção', at: a('inflamação'), icon: 'dot' }, { txt: 'Cárie sem tratamento', at: a('Cárie'), icon: 'dot' }, { txt: 'Prejudica o vizinho', at: a('prejudica'), icon: 'dot' }, { txt: 'Cistos e alterações', at: a('cistos'), icon: 'dot' }], gap: 118 }
      : { tipo: 'lista', tom: 'escuro', s: T.ext, e: T.quem, kicker: 'Quando a extração é indicada', titulo: 'Sinais de alerta', itens: [
        { txt: 'Inflamação ou infecção na gengiva', at: a('inflamação'), icon: 'dot' }, { txt: 'Cárie que não dá pra tratar', at: a('Cárie'), icon: 'dot' }, { txt: 'Prejudica o dente vizinho', at: a('prejudica'), icon: 'dot' }, { txt: 'Cistos e outras alterações', at: a('cistos'), icon: 'dot' }], gap: 150 },
    { tipo: 'lista', tom: 'claro', s: T.quem, e: T.cta, kicker: 'Quem decide?', titulo: 'Não é…', itens: [
      { txt: 'A idade', at: a('idade'), icon: 'x' }, { txt: 'O amigo que fez', at: a('amigo'), icon: 'x' }, { txt: 'Exame clínico', at: a('exame clínico') }, { txt: 'Radiografia', at: a('radiografia') }, { txt: 'O caminho mais seguro', at: a('seguro') }],
      destaque: [{ txt: 'É a avaliação', at: a('avaliação'), y: 1110, size: 62 }], gap: 120 },
    { tipo: 'cta', tom: 'escuro', s: T.cta, e: dur, link: a('link'), final: { txt: 'Manda pro amigo do siso', icon: 'enviar', at: a('manda') } },
  ];
  // o destaque "É a avaliação" sobrepõe a lista: aparece entre "amigo" e "exame"
  return { nome: '2_siso', scenes, words: w, dur };
}

function carie() {
  const w = carregarPalavras('3_carie'); const a = ancora(w); const dur = w[w.length - 1].e + 1.6;
  const T = { ola: a('Olá'), comeca: a('A cárie começa'), inicio: a('No começo'), prev: a('Para prevenir'), rest: a('Quando a cárie'), cta: a('Me chama') };
  const car = temImg('carie_molar'), acu = temImg('acucar');
  const scenes = [
    { tipo: 'abertura', tom: 'escuro', s: 0, e: T.ola, il: 'carie', kicker: 'Cárie', titulo: 'Não dói = está tudo bem?', extra: [{ txt: 'Nem sempre.', at: a('Nem sempre') }] },
    { tipo: 'perfil', s: T.ola, e: T.comeca, foto: 'mesa', pos: '50% 22%' },
    acu
      ? { tipo: 'foto', tom: 'claro', s: T.comeca, e: T.inicio, img: 'acucar', ih: 440, cred: cred('acucar'), kicker: 'Como começa', itens: [
        { txt: 'Bactérias da placa', at: a('bactérias') }, { txt: '+ açúcar = ácidos', at: a('ácidos') }, { txt: 'Dente enfraquece', at: a('enfraquecendo'), icon: 'x' }], gap: 124 }
      : { tipo: 'lista', tom: 'claro', s: T.comeca, e: T.inicio, il: 'acucar', kicker: 'Como começa', itens: [
        { txt: 'Bactérias da placa', at: a('bactérias') }, { txt: '+ açúcar = ácidos', at: a('ácidos') }, { txt: 'Dente enfraquece', at: a('enfraquecendo'), icon: 'x' }] },
    { tipo: 'lista', tom: 'escuro', s: T.inicio, e: T.prev, il: 'carie', kicker: 'Primeiros sinais', itens: [
      { txt: 'Manchinha branca', at: a('manchinha'), icon: 'dot' }, { txt: 'Sem dor nenhuma', at: a('sem dor'), icon: 'dot' }, { txt: 'Pode ser controlada', at: a('controladas') }] },
    { tipo: 'lista', tom: 'off', s: T.prev, e: T.rest, il: 'escova', kicker: 'Para prevenir', itens: [
      { txt: 'Creme dental com flúor, 2x/dia', at: a('flúor') }, { txt: 'Fio dental', at: a('fio dental') }, { txt: 'Menos açúcar entre refeições', at: a('beliscos') }] },
    car
      ? { tipo: 'foto', tom: 'escuro', s: T.rest, e: T.cta, img: 'carie_molar', ih: 480, cred: cred('carie_molar'), kicker: 'Quando já abriu um buraquinho', itens: [
        { txt: 'Restauração devolve forma e função', at: a('restauração') }], destaque: [{ txt: 'Descubra cedo', at: a('descobrir cedo'), y: 1090 }] }
      : { tipo: 'lista', tom: 'escuro', s: T.rest, e: T.cta, il: 'restauracao', kicker: 'Quando já abriu um buraquinho', itens: [
        { txt: 'Restauração devolve forma e função', at: a('restauração') }], destaque: [{ txt: 'Descubra cedo', at: a('descobrir cedo'), y: 1090 }] },
    { tipo: 'cta', tom: 'escuro', s: T.cta, e: dur, link: a('link'), final: { txt: 'Salva este vídeo', icon: 'salvar', at: a('salva') } },
  ];
  return { nome: '3_carie', scenes, words: w, dur };
}

module.exports = { facetas, siso, carie };
