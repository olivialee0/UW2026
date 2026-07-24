// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vsvbits_to_curr.h for the primary calling header

#include "Vsvbits_to_curr__pch.h"

void Vsvbits_to_curr___024root___ctor_var_reset(Vsvbits_to_curr___024root* vlSelf);

Vsvbits_to_curr___024root::Vsvbits_to_curr___024root(Vsvbits_to_curr__Syms* symsp, const char* namep)
    : __VdlySched{*symsp->_vm_contextp__}
 {
    vlSymsp = symsp;
    vlNamep = strdup(namep);
    // Reset structure values
    Vsvbits_to_curr___024root___ctor_var_reset(this);
}

void Vsvbits_to_curr___024root::__Vconfigure(bool first) {
    (void)first;  // Prevent unused variable warning
}

Vsvbits_to_curr___024root::~Vsvbits_to_curr___024root() {
    VL_DO_DANGLING(std::free(const_cast<char*>(vlNamep)), vlNamep);
}
