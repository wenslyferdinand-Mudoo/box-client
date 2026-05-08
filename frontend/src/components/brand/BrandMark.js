import React from 'react';
import { Box } from 'lucide-react';

export function BrandMark({ size = 28, withText = true, className = '' }) {
  return (
    <div className={`flex items-center gap-2 ${className}`} data-testid="brand-mark">
      <div
        className="flex items-center justify-center rounded-lg"
        style={{
          width: size,
          height: size,
          background:
            'linear-gradient(135deg, hsla(170, 86%, 56%, 0.18), hsla(170, 86%, 56%, 0.04))',
          border: '1px solid hsl(var(--border-strong))',
        }}
      >
        <Box className="h-4 w-4 text-[hsl(var(--accent))]" strokeWidth={1.75} />
      </div>
      {withText && (
        <div className="leading-tight">
          <div className="text-sm font-semibold tracking-tight">Box Client</div>
          <div className="text-[10px] text-muted-foreground">CRM • Abonnements</div>
        </div>
      )}
    </div>
  );
}
