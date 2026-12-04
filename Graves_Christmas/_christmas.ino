// Christmas adaptations of the existing breathing, bands, tide, meteor and
// sparkle effects. Each frame depends on elapsed time, never a blocking delay.
uint8_t renderChristmasGlow(uint32_t ms) {
  const uint8_t breath=uint8_t(130u+uint16_t(sin8(uint8_t(ms/24)))*125u/255u);
  for(uint16_t i=0;i<pixelCount;++i){
    pixels[i]=(i/5)%2 ? CRGB(0,210,35) : CRGB(255,8,3);
    pixels[i].nscale8_video(breath);
  }
  return outputBrightness;
}
uint8_t renderPeppermint(uint32_t ms) {
  for(uint16_t i=0;i<pixelCount;++i){
    const uint8_t p=(i+ms/180)%12;
    pixels[i]=p<6 ? CRGB(255,5,5) : CRGB(255,220,180);
  }
  return outputBrightness;
}
uint8_t renderWinterTide(uint32_t ms) {
  for(uint16_t i=0;i<pixelCount;++i){
    const uint8_t wave=sin8(uint8_t(i*5-ms/55));
    pixels[i]=blend(CRGB(4,35,160),CRGB(200,235,255),wave);
  }
  return outputBrightness;
}
uint8_t renderShootingStars(uint32_t ms) {
  fill_solid(pixels,pixelCount,CRGB(0,0,12));
  const uint16_t head=(ms/60)%pixelCount;
  for(uint8_t star=0;star<3;++star){
    for(uint8_t tail=0;tail<12;++tail){
      uint16_t at=(head+star*(pixelCount/3)+pixelCount-tail)%pixelCount;
      CRGB c(255,190,75); c.nscale8_video(255-tail*21); pixels[at]=c;
    }
  }
  return outputBrightness;
}
uint8_t renderTwinklingTree(uint32_t ms) {
  for(uint16_t i=0;i<pixelCount;++i){
    pixels[i]=(i%11==0)?CRGB(160,3,0):CRGB(0,65,10);
    // Per-pixel phases prevent a synchronized whole-string flash.
    const uint8_t wave=sin8(uint8_t(ms/12+i*73));
    if(wave>235) pixels[i]=blend(pixels[i],CRGB(255,240,200),uint8_t((wave-235)*12));
  }
  return outputBrightness;
}
uint8_t renderGoldenGlow(uint32_t ms) {
  for(uint16_t i=0;i<pixelCount;++i){
    pixels[i]=blend(CRGB(150,65,8),CRGB(255,220,145),sin8(uint8_t(i*17+ms/60)));
  }
  return outputBrightness;
}
