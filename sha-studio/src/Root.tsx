import {L001Thumb} from './L001Thumb';
import {L002Thumb} from './L002Thumb';
import {L002, L2_FPS, L2_DURATION} from './L002';
import {L001, L1_FPS, L1_DURATION} from './L001';
import {Trailer, TR_FPS, TR_DURATION} from './Trailer';
import { Composition, Still } from "remotion";
import { DURATION, FPS, Short001 } from "./Short001";
import { Thumb001, Thumb001Wide } from "./Thumb001";
import { Avatar, Banner } from "./ChannelArt";
import { StyleDiorama, StyleHolo, StyleClay } from "./StyleTest";
import { FrameHook, FrameSubtract, FrameVerdict } from "./StyleFrames";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="Short001" component={Short001} width={1080} height={1920} fps={FPS} durationInFrames={DURATION * FPS} />
      <Still id="StyleHook" component={FrameHook} width={1080} height={1920} />
      <Still id="StyleSubtract" component={FrameSubtract} width={1080} height={1920} />
      <Still id="StyleVerdict" component={FrameVerdict} width={1080} height={1920} />
      <Still id="Banner" component={Banner} width={2560} height={1440} />
      <Still id="Avatar" component={Avatar} width={800} height={800} />
      <Still id="Thumb001" component={Thumb001} width={1080} height={1920} />
      <Still id="L002Thumb" component={L002Thumb} width={1280} height={720} />
      <Still id="Thumb001Wide" component={Thumb001Wide} width={1280} height={720} />
<Composition id="Trailer" component={Trailer} durationInFrames={TR_FPS * TR_DURATION} fps={TR_FPS} width={1920} height={1080} />
<Composition id="L001" component={L001} durationInFrames={L1_FPS * L1_DURATION} fps={L1_FPS} width={1920} height={1080} />
<Composition id="L002" component={L002} durationInFrames={L2_FPS * L2_DURATION} fps={L2_FPS} width={1920} height={1080} />
<Still id="L001Thumb" component={L001Thumb} width={1280} height={720} />
<Still id="StyleDiorama" component={StyleDiorama} width={1920} height={1080} />
<Still id="StyleHolo" component={StyleHolo} width={1920} height={1080} />
<Still id="StyleClay" component={StyleClay} width={1920} height={1080} />
</>
  );
};
