import React from 'react';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import useBaseUrl from '@docusaurus/useBaseUrl';
import labels from './labels.json';
import styles from './styles.module.css';

export default function ElxrFilesystem() {
  const {i18n: {currentLocale}} = useDocusaurusContext();
  const locale = labels[currentLocale] ? currentLocale : 'en';
  const text = labels[locale];
  const source = useBaseUrl(`/img/firmware-update/elxr3-filesystem-${locale}.svg`);
  return (
    <figure className={styles.figure}>
      <div className={styles.viewport} tabIndex={0} role="region" aria-label={text.title}>
        <a href={source} target="_blank" rel="noreferrer" aria-label={text.open}>
          <img className={styles.diagram} src={source} alt={text.alt} width="1440" height="624" loading="lazy" />
        </a>
      </div>
      <figcaption className={styles.caption}>
        {text.caption}
        <span className={styles.mobileHint}>{text.scroll}</span>
      </figcaption>
    </figure>
  );
}
