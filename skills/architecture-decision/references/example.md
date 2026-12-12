# Example

An ArchitectureDecision that meets the acceptance criteria. The content is in the language of the project.

> **Title:** The integration between Billing and Collections uses asynchronous messaging.
>
> **Status:** Accepted.
>
> **Context:** Collections needs to know each invoice issued (FunctionalRequirement RF-112). Billing issues peaks of ten thousand invoices per hour at month end, and its response time to users is two seconds at most (ServiceObjectives OS-03). Collections has weekly maintenance windows.
>
> **Considered options:**
>
> | Option | Decoupling under unavailability | Impact on Billing response time | Operational complexity |
> |---|---|---|---|
> | Synchronous call to a Collections API | Low | High | Low |
> | Asynchronous messaging with a broker | High | Low | Medium |
>
> **Decision:** Billing publishes an event for each invoice issued, and Collections consumes it from a queue.
>
> **Rationale:** Asynchronous messaging keeps the Billing response time during the peaks and absorbs the Collections maintenance windows.
>
> **Consequences:** Design defines the event in AsyncAPI. Construction incorporates the messaging broker. Operations monitors the queue depth. Collections works with eventual consistency: an invoice can appear with a delay of a few seconds.
>
> **Relations:** Relates to DA-07, which adopts the organization's messaging broker.
