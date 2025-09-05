function startChat(roomName, userId) {
    const chatSocket = new WebSocket(
        'ws://' + window.location.host + '/ws/chat/' + roomName + '/'
    );

    chatSocket.onmessage = function(e) {
        const data = JSON.parse(e.data);
        document.querySelector('#chat-log').innerHTML += '<p><b>' + data.user + ':</b> ' + data.message + '</p>';
    };

    document.querySelector('#chat-message-submit').onclick = function(e) {
        const input = document.querySelector('#chat-message-input');
        const message = input.value;
        chatSocket.send(JSON.stringify({ 'user': userId, 'message': message }));
        input.value = '';
    };
}
