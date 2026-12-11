import { Still } from "remotion";
import { FrameHook, FrameSubtract, FrameVerdict } from "./StyleFrames";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Still id="StyleHook" component={FrameHook} width={1080} height={1920} />
      <Still id="StyleSubtract" component={FrameSubtract} width={1080} height={1920} />
      <Still id="StyleVerdict" component={FrameVerdict} width={1080} height={1920} />
    </>
  );
};
