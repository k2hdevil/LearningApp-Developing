import { useEffect, useState } from 'react';
import { useLocale } from '../contexts/LocaleContext';
import { getStrings } from '../i18n/strings';
import './DiagramImage.css';

/**
 * 아키텍처 다이어그램 이미지.
 *
 * `![설명](/diagrams/<이름>.<ko|en>.png)` 로 쓴 이미지를 그림 상자로 렌더합니다.
 * 그림은 pipeline/diagrams 의 키트로 만든 PNG 이고 webapp/public/diagrams/ 에 있습니다.
 *
 * - 설명(alt)을 캡션으로 보여 줍니다. alt 는 스크린 리더용 대체 텍스트이기도 합니다.
 * - 클릭하면 모달로 확대되고 ESC·배경 클릭으로 닫힙니다.
 * - 배경은 다크 모드에서도 흰색으로 고정합니다. 그림의 선·글자가 어두운 색이라
 *   어두운 배경에서는 보이지 않습니다.
 *
 * <p> 안에 들어가므로 div 가 아니라 span 으로 만듭니다(div 는 p 안에서 잘못된 중첩).
 */
export default function DiagramImage({ src, alt }) {
  const { locale } = useLocale();
  const text = getStrings(locale);
  const [zoomed, setZoomed] = useState(false);
  const [failed, setFailed] = useState(false);

  useEffect(() => {
    if (!zoomed) return undefined;
    const onKeyDown = (event) => {
      if (event.key === 'Escape') setZoomed(false);
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [zoomed]);

  if (failed) {
    return (
      <span className="diagram-error" role="alert">
        {text.diagramErrorPrefix}: {alt || src}
      </span>
    );
  }

  return (
    <span className="diagram-figure">
      <span
        className="diagram-frame"
        role="button"
        tabIndex={0}
        aria-label={`${text.diagramZoom}: ${alt}`}
        onClick={() => setZoomed(true)}
        onKeyDown={(event) => {
          if (event.key === 'Enter' || event.key === ' ') {
            event.preventDefault();
            setZoomed(true);
          }
        }}
      >
        <img
          className="diagram-image"
          src={src}
          alt={alt}
          onError={() => setFailed(true)}
        />
      </span>
      {alt && <span className="diagram-caption">{alt}</span>}
      {zoomed && (
        <span
          className="diagram-overlay"
          role="button"
          tabIndex={0}
          aria-label={text.diagramZoomClose}
          onClick={() => setZoomed(false)}
          onKeyDown={(event) => {
            if (event.key === 'Enter' || event.key === ' ') setZoomed(false);
          }}
        >
          <span className="diagram-modal">
            <img className="diagram-modal-image" src={src} alt={alt} />
          </span>
        </span>
      )}
    </span>
  );
}
