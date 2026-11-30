/**
 * teste_revezamento_completo.js
 * Testa o sorteio completo com o elenco oficial da turma do IFBA (35 atletas)
 * e valida a regra de revezamento de jogadores.
 */

const assert = require('assert');
const Sorteio = require('./sorteio.js');
const elencoOficial = require('./data/jogadores.json');

console.log('⚽ Executando Sorteio do Baba com Elenco Oficial (35 atletas)...\n');

// 1. Sorteio de 4 times de 6 (24 titulares + 11 reservas distribuídos)
const resultado = Sorteio.sortearTimes(elencoOficial, {
  numTimes: 4,
  tamanhoTime: 6,
  excedente: 'reservas',
  modoGoleiro: 'com',
  seed: 12345
});

assert.strictEqual(resultado.times.length, 4, 'Devem ser formados 4 times');
console.log(`✓ 4 Times formados com sucesso! Diferença geral de OVR: ${resultado.diferencaOVR.toFixed(2)} | Titulares: ${resultado.diferencaTitulares.toFixed(2)}`);

// Valida cada time
resultado.times.forEach(t => {
  console.log(`\n--------------------------------------------------`);
  console.log(`📋 ${t.nome} (Média Geral: ${t.mediaOVR} OVR | Titulares: ${t.mediaTitulares} OVR)`);
  console.log(`   Titulares (${t.jogadores.length}): ${t.jogadores.map(j => `${j.nome.split(' ')[0]} [${j.papel}] (${j.status || 'mensalista'})`).join(', ')}`);
  console.log(`   Reservas (${t.reservas.length}): ${t.reservas.map(j => `${j.nome.split(' ')[0]} [${j.posicao}] (${j.status || 'mensalista'})`).join(', ')}`);
  
  assert.ok(t.escalaRevezamento, 'Time deve possuir escala de revezamento');
  assert.ok(t.escalaRevezamento.length >= 5, 'Escala deve possuir múltiplas rodadas');

  console.log(`   🔄 Cronograma de Revezamento (${t.escalaRevezamento.length} partidas):`);
  t.escalaRevezamento.slice(0, 4).forEach((rodada, idx) => {
    if (idx === 0) {
      console.log(`      Rodada 1 (Abertura): 6 em quadra, ${rodada.noBanco.length} no banco.`);
    } else {
      console.log(`      Rodada ${rodada.rodadaTime}:`);
      rodada.trocas.forEach(tr => {
        console.log(`         ⇆ ${tr.descricao} [${tr.tipo}] -> Motivo: ${tr.motivo}`);
        
        // Validação da regra do usuário:
        const entraEhConv = (tr.entra.status === 'convidado' || tr.entra.categoria === 'convidado');
        const saiEhConv = (tr.sai.status === 'convidado' || tr.sai.categoria === 'convidado');

        if (entraEhConv && saiEhConv) {
          assert.strictEqual(tr.tipo, 'convidado-convidado', 'Convidado com convidado deve ter tipo correto');
        } else if (entraEhConv && !saiEhConv) {
          assert.strictEqual(tr.tipo, 'convidado-fixo', 'Convidado com fixo deve ter tipo correto');
        }
      });
      console.log(`         Em Quadra: ${rodada.emQuadra.map(j => `${j.nome.split(' ')[0]} [${j.papel}]`).join(', ')}`);
      console.log(`         No Banco: ${rodada.noBanco.map(j => `${j.nome.split(' ')[0]} (${j.status || 'mensalista'})`).join(', ')}`);
    }

    // Valida que em cada rodada a formação tem 6 atletas e formação oficial
    assert.strictEqual(rodada.emQuadra.length, 6, 'Devem haver 6 atletas em quadra');
    const papeis = rodada.emQuadra.map(j => j.papel);
    assert.ok(papeis.includes('GOL'), 'Deve possuir goleiro');
    assert.strictEqual(papeis.filter(p => p === 'ZAG').length, 2, 'Devem possuir 2 zagueiros');
    assert.strictEqual(papeis.filter(p => p === 'ALA').length, 2, 'Devem possuir 2 alas');
    assert.ok(papeis.includes('ATA'), 'Deve possuir 1 centroavante');
  });

  // Validação: TODOS os atletas do time devem revezar (jogar e ir ao banco)
  const todosAtletasTime = t.jogadores.concat(t.reservas);
  todosAtletasTime.forEach(at => {
    if (t.goleiro && t.goleiro.tipo === 'fixo' && at.id === t.goleiro.jogador.id) {
      return; // Goleiro único joga todas no gol
    }
    const jogou = t.escalaRevezamento.some(e => e.emQuadra.some(j => j.id === at.id));
    const descansou = t.escalaRevezamento.some(e => e.noBanco.some(j => j.id === at.id));
    assert.ok(jogou, `Atleta ${at.nome} DEVE jogar pelo menos uma partida no rodízio`);
    assert.ok(descansou, `Atleta ${at.nome} DEVE descansar no banco em pelo menos uma partida no rodízio`);
  });
});

// 2. Geração de Partidas do Baba
const partidas = Sorteio.gerarPartidas(resultado, 8);
assert.strictEqual(partidas.length, 8, 'Devem ser geradas 8 partidas');

console.log(`\n==================================================`);
console.log(`🏆 CRONOGRAMA DE PARTIDAS DO BABA (RODÍZIO COM ESCALAÇÃO):`);
partidas.forEach(p => {
  console.log(`\nPartida #${p.numero}: ${p.timeA} x ${p.timeB}`);
  console.log(`   🧤 Goleiros: ${p.goleiroTimeA} x ${p.goleiroTimeB}`);
  if (p.escalacaoA && p.escalacaoA.trocas && p.escalacaoA.trocas.length > 0) {
    console.log(`   🔄 Trocas ${p.timeA}: ${p.escalacaoA.trocas.map(t => t.descricao).join(' | ')}`);
  }
  if (p.escalacaoB && p.escalacaoB.trocas && p.escalacaoB.trocas.length > 0) {
    console.log(`   🔄 Trocas ${p.timeB}: ${p.escalacaoB.trocas.map(t => t.descricao).join(' | ')}`);
  }
});

console.log(`\n🎉 Todos os testes de validação do revezamento individual passaram com 100% de sucesso!`);
