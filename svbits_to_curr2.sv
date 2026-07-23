//bits_to_curr2.sv

//version 2: data_in = 4 bits

// each posedge clk there's a set of bits coming in as 4'b
// current takes 900ns to generate one comb. each bit enters every 1ns. I chose to save those bit sets as comb in comb_memory
module bits_to_curr #(
    parameter int DATA_WIDTH = 64,
    parameter int SIZE = 1000
)(
    input logic clk,
    input wire rst,
    input wire valid_in,
    input logic [3:0] data_in, // input PAM4 bits, 0,1 depending on the two, i set up 0,1,2,or-> [00], [01], etc
    output logic [DATA_WIDTH-1:0] data_out, // smooth PAM4
    output wire out_valid
);

    localparam int addr_w = $clog2(SIZE);
    logic [addr_w-1:0] addr; // addr for reading each current point
    //logic [addr_w-1:0] counter; // addr for saving comb values
    //logic [addr_w-1:0] i; // addr for choosing comb values from the array to get the current. updated once each case is done
    logic [3:0] comb;
    logic ready;
    logic [10:0] n_datain; // number of data ins
    
    
    logic [DATA_WIDTH-1:0] mem0000 [0:SIZE-1];
    logic [DATA_WIDTH-1:0] mem0001 [0:SIZE-1];
    logic [DATA_WIDTH-1:0] mem0010 [0:SIZE-1];
    logic [DATA_WIDTH-1:0] mem0011 [0:SIZE-1];
    logic [DATA_WIDTH-1:0] mem0100 [0:SIZE-1];
    logic [DATA_WIDTH-1:0] mem0101 [0:SIZE-1];
    logic [DATA_WIDTH-1:0] mem0110 [0:SIZE-1];
    logic [DATA_WIDTH-1:0] mem0111 [0:SIZE-1];
    logic [DATA_WIDTH-1:0] mem1000 [0:SIZE-1];
    logic [DATA_WIDTH-1:0] mem1001 [0:SIZE-1];
    logic [DATA_WIDTH-1:0] mem1010 [0:SIZE-1];
    logic [DATA_WIDTH-1:0] mem1011 [0:SIZE-1];
    logic [DATA_WIDTH-1:0] mem1100 [0:SIZE-1];
    logic [DATA_WIDTH-1:0] mem1101 [0:SIZE-1];
    logic [DATA_WIDTH-1:0] mem1110 [0:SIZE-1];
    logic [DATA_WIDTH-1:0] mem1111 [0:SIZE-1];

    initial begin
        // all 16 of these
        $readmemh("i0000.hex", mem0000);
        $readmemh("i0001.hex", mem0001);
        $readmemh("i0010.hex", mem0010);
        $readmemh("i0011.hex", mem0011);
        $readmemh("i0100.hex", mem0100);
        $readmemh("i0101.hex", mem0101);
        $readmemh("i0110.hex", mem0110);
        $readmemh("i0111.hex", mem0111);
        $readmemh("i1000.hex", mem1000);
        $readmemh("i1001.hex", mem1001);
        $readmemh("i1010.hex", mem1010);
        $readmemh("i1011.hex", mem1011);
        $readmemh("i1100.hex", mem1100);
        $readmemh("i1101.hex", mem1101);
        $readmemh("i1110.hex", mem1110);
        $readmemh("i1111.hex", mem1111);
    end


    always_ff @(posedge clk or posedge rst) begin 
        if (rst) begin
            comb    <= 4'b0000;
            addr    <= '0;
            ready   <= '0;
        end
        else begin
            if (addr == 1000) begin
                addr <= 0;
                ready <= 1;
          
            end
            else begin
                addr <= addr+1;
                ready <= 0;
            end
        end
    end

    if counter 


    // there are 1000 values in each mem file and addr must go through all 0-999 in mems in one clk bit
    // Load hex file
    always_comb begin
        case (data_in)//(comb_memory[i])    
            4'b0000: data_out = mem0000[addr]; 
            4'b0001: data_out = mem0001[addr];
            4'b0010: data_out = mem0010[addr];
            4'b0011: data_out = mem0011[addr];
            4'b0100: data_out = mem0100[addr];
            4'b0101: data_out = mem0101[addr];
            4'b0110: data_out = mem0110[addr];
            4'b0111: data_out = mem0111[addr];
            4'b1000: data_out = mem1000[addr];
            4'b1001: data_out = mem1001[addr];
            4'b1010: data_out = mem1010[addr];
            4'b1011: data_out = mem1011[addr];
            4'b1100: data_out = mem1100[addr];
            4'b1101: data_out = mem1101[addr];
            4'b1110: data_out = mem1110[addr];
            4'b1111: data_out = mem1110[addr];
            default: data_out = '0;  
        endcase
    end
    



endmodule