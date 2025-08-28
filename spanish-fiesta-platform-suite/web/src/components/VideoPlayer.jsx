import React from 'react';

function VideoPlayer({ src, captions }) {
  return (
    <div>
      <video controls width="500">
        <source src={src} type="video/mp4" />
        {captions && <track kind="captions" src={captions} srcLang="es" label="Spanish" default />}
        Your browser does not support the video tag.
      </video>
      <p>Watch, listen, and learn with native speakers!</p>
    </div>
  );
}

export default VideoPlayer;