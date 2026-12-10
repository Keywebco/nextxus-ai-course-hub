import React from 'react';
import {
  STANDARD_BOT_URL,
  STANDARD_BOT_ALT,
  BOT_SPECTRA,
} from '../data/federationAssets';

/**
 * SpectralBot — Architect SFUI-004 R3 unified bot icon.
 *
 * Renders the canonical winged-bot base image with one of four
 * spectral filters applied so its role is identifiable at a glance.
 * Every bot UI element in the app uses this component; no custom bot
 * artwork or placeholder icons are permitted.
 *
 * Props:
 *   spectrum   "blue" | "purple" | "red" | "gold"  (required)
 *   size       number (px, default 40)
 *   ring       boolean — draws a thin accent-colored ring
 *   glow       boolean — adds an outer accent glow
 *   className  passthrough for layout
 *   alt        accessible alt text (defaults to "<role> bot")
 */
export default function SpectralBot({
  spectrum = 'blue',
  size = 40,
  ring = true,
  glow = false,
  className = '',
  alt,
  'data-testid': testId,
}) {
  const spec = BOT_SPECTRA[spectrum] || BOT_SPECTRA.blue;
  const dim = `${size}px`;
  return (
    <span
      className={className}
      data-testid={testId || `spectral-bot-${spectrum}`}
      data-spectrum={spectrum}
      style={{
        display: 'inline-block',
        width: dim,
        height: dim,
        borderRadius: '50%',
        overflow: 'hidden',
        position: 'relative',
        border: ring ? `2px solid ${spec.accent}` : 'none',
        boxShadow: glow ? `0 0 14px ${spec.accent}99` : 'none',
        background: '#000',
        flexShrink: 0,
        verticalAlign: 'middle',
      }}
      title={`${spec.label} bot`}
    >
      <img
        src={STANDARD_BOT_URL}
        alt={alt || `${spec.label} bot — ${STANDARD_BOT_ALT}`}
        loading="eager"
        decoding="async"
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'cover',
          filter: spec.filter,
          display: 'block',
        }}
      />
    </span>
  );
}
