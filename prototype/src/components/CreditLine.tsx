import { Fragment } from 'react'
import { SITE_CREDIT_SCHOOL, SITE_CREDIT_TEAM, TEAM_MEMBERS } from '../config'

/** Team and university credit, shown at the end of every page footer. */
export function CreditLine() {
  return (
    <div className="site-credit">
      <p>
        Built by the {SITE_CREDIT_TEAM} team at{' '}
        <a href={SITE_CREDIT_SCHOOL.url} target="_blank" rel="noreferrer">
          {SITE_CREDIT_SCHOOL.name}
        </a>
        , for PNWER
      </p>
      {TEAM_MEMBERS.length > 0 && (
        <p>
          Team:{' '}
          {TEAM_MEMBERS.map((name, i) => (
            <Fragment key={name}>
              <span className="nowrap">{name}</span>
              {i < TEAM_MEMBERS.length - 1 ? ' · ' : ''}
            </Fragment>
          ))}
        </p>
      )}
    </div>
  )
}
