function cadastro() {
  window.location.href = "/2 pagina de cadastro"
}
function login() {
  window.location.href = "/pagina_login"
}

function inicializarChatbot(config = {}) {
  const input = document.getElementById(config.inputId || 'user-input');
  const sendBtn = document.getElementById(config.sendButtonId || 'send-btn');
  const messagesContainer = document.getElementById(config.messagesContainerId || 'chat-messages');

  if (!input || !sendBtn || !messagesContainer) {
    console.error('Elementos do chatbot não encontrados. Verifique os IDs.');
    return;
  }

  input.addEventListener('keypress', function (e) {
    if (e.key === 'Enter') {
      enviarMensagem();
    }
  });

  sendBtn.addEventListener('click', enviarMensagem);

  function enviarMensagem() {
    const texto = input.value.trim();
    if (texto === '') return;

    adicionarMensagem(texto, 'user');
    input.value = '';

    setTimeout(() => {
      const resposta = gerarRespostaBot(texto);
      adicionarMensagem(resposta, 'bot');
    }, 600);
  }

  function adicionarMensagem(texto, tipo) {
    const msg = document.createElement('div');
    msg.classList.add('message', tipo === 'user' ? 'user-message' : 'bot-message');
    msg.textContent = texto;
    messagesContainer.appendChild(msg);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
  }

  function gerarRespostaBot(texto) {
    const t = texto.toLowerCase();

    if (t.includes('oi') || t.includes('olá')) return 'Oi! Tudo bem? 😊';
    if (t.includes('ajuda')) return 'Claro! Como posso te ajudar?';
    if (t.includes('mentoria')) return 'A mentoria é um serviço gratuito que nossos mentores oferecem em busca de ajudar pessoas que estão inseguras e não sabem o que querem para si.';
    if (t.includes('tchau')) return 'Tchau! Até a próxima.';

    return 'Desculpe, ainda não entendi. Pode tentar perguntar de outra forma?';
  }
}
