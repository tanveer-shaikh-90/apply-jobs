-- staging model for job alerts
with raw as (
    select
        id,
        subject,
        body
    from {{ source('raw','job_alerts') }}
)

select * from raw
