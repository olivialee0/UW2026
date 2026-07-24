// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Symbol table internal header
//
// Internal details; most calling programs do not need this header,
// unless using verilator public meta comments.

#ifndef VERILATED_VSVBITS_TO_CURR__SYMS_H_
#define VERILATED_VSVBITS_TO_CURR__SYMS_H_  // guard

#include "verilated.h"

// INCLUDE MODEL CLASS

#include "Vsvbits_to_curr.h"

// INCLUDE MODULE CLASSES
#include "Vsvbits_to_curr___024root.h"

// SYMS CLASS (contains all model state)
class alignas(VL_CACHE_LINE_BYTES) Vsvbits_to_curr__Syms final : public VerilatedSyms {
  public:
    // INTERNAL STATE
    Vsvbits_to_curr* const __Vm_modelp;
    VlDeleter __Vm_deleter;
    bool __Vm_didInit = false;

    // MODULE INSTANCE STATE
    Vsvbits_to_curr___024root      TOP;

    // CONSTRUCTORS
    Vsvbits_to_curr__Syms(VerilatedContext* contextp, const char* namep, Vsvbits_to_curr* modelp);
    ~Vsvbits_to_curr__Syms();

    // METHODS
    const char* name() const { return TOP.vlNamep; }
};

#endif  // guard
