import './BackButton.css';

export default function BackButton({ onBack, canGoBack }) {
  if (!canGoBack) return null;

  return (
    <button 
      className="back-button"
      onClick={onBack} 
      title="Gå tillbaka"
    >
      ←
    </button>
  );
}