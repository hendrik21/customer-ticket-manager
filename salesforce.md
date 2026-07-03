# Integración Salesforce - Propuesta Técnica

## 1. Objetos de Salesforce a Utilizar

| Objeto Estándar/Custom | Propósito |
|------------------------|-----------|
| **Account** | Sincronizar con clientes/empresas |
| **Contact** | Sincronizar con personas de contacto |
| **Case** | Sincronizar con tickets de soporte |
| **CaseComment** | Historial de comentarios en tickets |

## 2. Información a Sincronizar

### Bidireccional (Salesforce ↔ API)

| Entidad API | Objeto Salesforce | Campos Sincronizados |
|-------------|-------------------|----------------------|
| Customer | Account | Name, Email, Company, CreatedAt |
| Ticket | Case | Title (Subject), Description, Status, CustomerId (AccountId), CreatedAt |

### Mapeo de Estados

| API | Salesforce Case |
|-----|-----------------|
| `pendiente` | `New` |
| `en_progreso` | `Working` |
| `finalizado` | `Closed` |

### Mecanismo de Integración

- **Salesforce → API:** Apex Callout con Named Credentials
- **API → Salesforce:** Platform Events o Apex REST
- **Autenticación:** OAuth 2.0 JWT Bearer Flow

## 3. Ejemplo de Apex Trigger

```apex
trigger CaseSyncTrigger on Case (after insert, after update) {
    List<Case> casesToSync = new List<Case>();
    
    for (Case c : Trigger.new) {
        Case oldCase = Trigger.oldMap.get(c.Id);
        if (Trigger.isInsert || c.Status != oldCase.Status) {
            casesToSync.add(c);
        }
    }
    
    if (!casesToSync.isEmpty()) {
        CaseSyncService.syncToExternalAPI(casesToSync);
    }
}

public class CaseSyncService {
    @Future(callout=true)
    public static void syncToExternalAPI(List<Case> cases) {
        String endpoint = 'callout:SoporteAPI/api/v1/tickets/';
        
        for (Case c : cases) {
            HttpRequest req = new HttpRequest();
            req.setEndpoint(endpoint + c.Id + '/status');
            req.setMethod('PATCH');
            req.setHeader('Content-Type', 'application/json');
            req.setBody(JSON.serialize(new Map<String, String>{
                'status' => mapStatus(c.Status)
            }));
            
            Http http = new Http();
            HttpResponse res = http.send(req);
        }
    }
    
    private static String mapStatus(String sfStatus) {
        Map<String, String> mapping = new Map<String, String>{
            'New' => 'pendiente',
            'Working' => 'en_progreso',
            'Closed' => 'finalizado'
        };
        return mapping.get(sfStatus, 'pendiente');
    }
}
```

## 4. Ejemplo de Componente LWC

```html
<!-- ticketList.html -->
<template>
    <lightning-card title="Tickets de Soporte">
        <lightning-datatable
            key-field="id"
            data={tickets}
            columns={columns}
            onrowselection={handleRowSelection}>
        </lightning-datatable>
    </lightning-card>
</template>
```

```javascript
// ticketList.js
import { LightningElement, wire, track } from 'lwc';
import getTickets from '@salesforce/apex/TicketController.getTickets';
import updateTicketStatus from '@salesforce/apex/TicketController.updateStatus';

const COLUMNS = [
    { label: 'ID', fieldName: 'id', type: 'text' },
    { label: 'Título', fieldName: 'title', type: 'text' },
    { label: 'Estado', fieldName: 'status', type: 'text' },
    { label: 'Fecha', fieldName: 'createdAt', type: 'date' }
];

export default class TicketList extends LightningElement {
    @track tickets = [];
    columns = COLUMNS;

    @wire(getTickets)
    wiredTickets({ error, data }) {
        if (data) {
            this.tickets = data;
        } else if (error) {
            console.error(error);
        }
    }

    handleStatusChange(event) {
        const ticketId = event.detail.ticketId;
        const newStatus = event.detail.status;
        updateTicketStatus({ ticketId, status: newStatus })
            .then(() => {
                this.refreshTickets();
            });
    }
}
```

## 5. Exposición mediante Experience Cloud

### Estrategia

1. **Customer Portal** - Sitio de Experience Cloud para clientes
2. **Componentes expuestos:**
   - `TicketList` - Lista de tickets del cliente
   - `TicketCreation` - Formulario para crear tickets
   - `TicketDetail` - Vista detallada con historial

### Configuración

- **Perfil:** "Customer Community User"
- **Sharing Sets:** Acceso a Cases relacionados con la Account del usuario
- **Audience Targeting:** Segmentación por tipo de cliente

### Arquitectura de Integración

```
┌─────────────────┐         ┌─────────────────┐
│ Experience Cloud│◄───────►│   Salesforce    │
│   (Portal)      │         │     Core        │
└────────┬────────┘         └────────┬────────┘
         │                           │
         │      ┌─────────────────┐  │
         └─────►│  API Externa    │◄─┘
                │  (FastAPI)      │
                └────────┬────────┘
                         │
                ┌────────┴────────┐
                │  PostgreSQL +   │
                │    MongoDB      │
                └─────────────────┘
```

### Beneficios

- **Autoservicio:** Clientes crean y consultan tickets sin intervención manual
- **Trazabilidad:** Auditoría completa en MongoDB
- **Escalabilidad:** API desacoplada permite múltiples canales de entrada
- **Seguridad:** OAuth 2.0 + Named Credentials para integración segura
