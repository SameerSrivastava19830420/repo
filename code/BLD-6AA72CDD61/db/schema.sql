CREATE TABLE IF NOT EXISTS loan (
    id uuid NOT NULL,
    created_at timestamptz NOT NULL,
    PRIMARY KEY (id)
);

CREATE TABLE IF NOT EXISTS loancreaterequest (
    id uuid NOT NULL,
    created_at timestamptz NOT NULL,
    PRIMARY KEY (id)
);

CREATE TABLE IF NOT EXISTS loanresponse (
    id uuid NOT NULL,
    created_at timestamptz NOT NULL,
    PRIMARY KEY (id)
);

CREATE TABLE IF NOT EXISTS loanmaxtenorupdate (
    id uuid NOT NULL,
    created_at timestamptz NOT NULL,
    PRIMARY KEY (id)
);

CREATE TABLE IF NOT EXISTS bulkmaxtenorupdate (
    id uuid NOT NULL,
    created_at timestamptz NOT NULL,
    PRIMARY KEY (id)
);

CREATE TABLE IF NOT EXISTS loandeleteresponse (
    id uuid NOT NULL,
    created_at timestamptz NOT NULL,
    PRIMARY KEY (id)
);