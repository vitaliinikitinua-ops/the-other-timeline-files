import { Still } from "remotion";
import { Avatar, Banner } from "./ChannelArt";
import { FrameHook, FrameSubtract, FrameVerdict } from "./StyleFrames";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Still id="StyleHook" component={FrameHook} width={1080} height={1920} />
      <Still id="StyleSubtract" component={FrameSubtract} width={1080} height={1920} />
      <Still id="StyleVerdict" component={FrameVerdict} width={1080} height={1920} />
      <Still id="Banner" component={Banner} width={2560} height={1440} />
      <Still id="Avatar" component={Avatar} width={800} height={800} />
    </>
  );
};
