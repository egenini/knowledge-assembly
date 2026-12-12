# Example

An API that meets the acceptance criteria. The content is in the language of the project.

Abridged, in OpenAPI.

```yaml
openapi: 3.1.0
info:
  title: Delivery notes API
  description: Lookup of issued delivery notes, for the logistics systems of the customers.
  version: 1.2.0
  x-artifact-id: API-03
paths:
  /delivery-notes/{number}:
    get:
      summary: Get a delivery note by its number
      description: Answers RF-112. Returns only delivery notes of the authenticated customer.
      security:
        - oauth2: [delivery-notes.read]
      parameters:
        - name: number
          in: path
          required: true
          schema: { type: string, pattern: '^R-[0-9]{8}$' }
      responses:
        '200':
          description: The delivery note.
          content:
            application/json:
              schema: { $ref: '#/components/schemas/DeliveryNote' }
              examples:
                issued:
                  value: { number: R-00012345, date: '2026-11-30', status: issued }
        '404':
          description: No delivery note with that number exists for the customer. The consumer does not retry.
components:
  schemas:
    DeliveryNote:
      type: object
      required: [number, date, status]
      properties:
        number: { type: string }
        date: { type: string, format: date }
        status: { type: string, enum: [issued, delivered, voided] }
  securitySchemes:
    oauth2:
      type: oauth2
      flows:
        clientCredentials:
          tokenUrl: https://auth.example.com/token
          scopes: { delivery-notes.read: Read delivery notes }
```
