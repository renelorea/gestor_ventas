document.addEventListener('DOMContentLoaded', () => {
  const audioPlayer = document.getElementById('audio-player');
  const playPauseBtn = document.getElementById('play-pause-btn');
  const stopBtn = document.getElementById('stop-btn');
  const prevBtn = document.getElementById('prev-btn');
  const nextBtn = document.getElementById('next-btn');
  const progressBar = document.querySelector('.progress-bar');
  const songTitle = document.querySelector('.song-title');
  const artistName = document.querySelector('.artist-name');

  let isPlaying = false;
  
  // Lista de canciones (podrías cargarla desde una API o un JSON)
  const playlist = [
    { title: 'Canción 1', artist: 'Artista A', src: 'cancion1.mp3', artwork: 'https://via.placeholder.com/200' },
    { title: 'Canción 2', artist: 'Artista B', src: 'cancion2.mp3', artwork: 'https://via.placeholder.com/200' },
    { title: 'Canción 3', artist: 'Artista C', src: 'cancion3.mp3', artwork: 'https://via.placeholder.com/200' }
  ];
  let currentSongIndex = 0;

  // Cargar la primera canción
  loadSong(currentSongIndex);

  function loadSong(songIndex) {
    const song = playlist[songIndex];
    audioPlayer.src = song.src;
    songTitle.textContent = song.title;
    artistName.textContent = song.artist;
    // También puedes actualizar la imagen del álbum aquí
    document.querySelector('.artwork img').src = song.artwork;
  }

  // Funcionalidad del botón de Reproducir/Pausar
  playPauseBtn.addEventListener('click', () => {
    if (isPlaying) {
      audioPlayer.pause();
      playPauseBtn.textContent = '▶️';
    } else {
      audioPlayer.play();
      playPauseBtn.textContent = '⏸️';
    }
    isPlaying = !isPlaying;
  });

  // Funcionalidad del botón de Detener
  stopBtn.addEventListener('click', () => {
    audioPlayer.pause();
    audioPlayer.currentTime = 0;
    playPauseBtn.textContent = '▶️';
    isPlaying = false;
  });

  // Funcionalidad del botón de Siguiente
  nextBtn.addEventListener('click', () => {
    currentSongIndex = (currentSongIndex + 1) % playlist.length;
    loadSong(currentSongIndex);
    audioPlayer.play();
    playPauseBtn.textContent = '⏸️';
    isPlaying = true;
  });

  // Funcionalidad del botón de Anterior
  prevBtn.addEventListener('click', () => {
    currentSongIndex = (currentSongIndex - 1 + playlist.length) % playlist.length;
    loadSong(currentSongIndex);
    audioPlayer.play();
    playPauseBtn.textContent = '⏸️';
    isPlaying = true;
  });

  // Actualizar la barra de progreso
  audioPlayer.addEventListener('timeupdate', () => {
    const progressPercent = (audioPlayer.currentTime / audioPlayer.duration) * 100;
    progressBar.style.width = `${progressPercent}%`;
  });

  // Cuando la canción termina, pasar a la siguiente
  audioPlayer.addEventListener('ended', () => {
    currentSongIndex = (currentSongIndex + 1) % playlist.length;
    loadSong(currentSongIndex);
    audioPlayer.play();
  });
});