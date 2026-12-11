-- Runs once, after Pagila has loaded (files in this folder run in name order).
-- The cohort's Pagila lives in a schema called main, so we match it here:
-- every query you wrote against main.customer, main.rental etc. works unchanged.
ALTER SCHEMA public RENAME TO main;
CREATE SCHEMA public;
ALTER DATABASE pagila SET search_path TO main, public;
