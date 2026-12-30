import * as React from "react"
import { cn } from "@/lib/utils"

interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: "default" | "destructive" | "outline" | "secondary" | "ghost" | "link"
  size?: "default" | "sm" | "lg" | "icon"
}

const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(
  ({ className, variant = "default", size = "default", ...props }, ref) => {
    const baseStyles = "inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium transition-colors disabled:pointer-events-none disabled:opacity-50"
    const variants: Record<string, string> = {
      default: "pixel-button bg-primary text-primary-foreground hover:brightness-110",
      destructive: "pixel-button bg-destructive text-destructive-foreground hover:brightness-110",
      outline: "pixel-button bg-background text-foreground hover:bg-accent hover:text-accent-foreground",
      secondary: "pixel-button bg-secondary text-secondary-foreground hover:brightness-105",
      ghost: "focus-visible:outline focus-visible:outline-2 focus-visible:outline-ring hover:bg-accent hover:text-accent-foreground",
      link: "focus-visible:outline focus-visible:outline-2 focus-visible:outline-ring text-primary underline-offset-4 hover:underline",
    }
    const sizes: Record<string, string> = {
      default: "h-9 px-4 py-2",
      sm: "h-8 rounded-md px-3 text-xs",
      lg: "h-10 rounded-md px-8",
      icon: "h-9 w-9",
    }
    return (
      <button
        className={cn(baseStyles, variants[variant] ?? "", sizes[size] ?? "", className)}
        ref={ref}
        {...props}
      />
    )
  }
)
Button.displayName = "Button"

export { Button }
export type { ButtonProps }
