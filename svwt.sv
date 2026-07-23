//module for generating smooth PAM4 curve

// at every clk == 1, there's a transformation
module wt #(
    parameter int DATA_WIDTH = 64,
    parameter int SIZE = 1000
)(
    input logic clk,
    input wire rst,
    input wire valid_in,
    input wire [1:0] data_in, // input PAM4 bits, 0,1 depending on the two, i set up 0,1,2,or-> [00], [01], etc
    output logic [DATA_WIDTH-1:0] data_out, // smooth PAM4
    output wire out_valid
);

    localparam int addr_w = $clog2(SIZE);
    logic [addr_w-1:0] addr;
    logic [1:0] prev; 
    logic [1:0] curr;
    logic [3:0] comb;
    
    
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
        $readmemh("d0000.hex", mem0000);
        $readmemh("d0001.hex", mem0001);
        $readmemh("d0010.hex", mem0010);
        $readmemh("d0011.hex", mem0011);
        $readmemh("d0100.hex", mem0100);
        $readmemh("d0101.hex", mem0101);
        $readmemh("d0110.hex", mem0110);
        $readmemh("d0111.hex", mem0111);
        $readmemh("d1000.hex", mem1000);
        $readmemh("d1001.hex", mem1001);
        $readmemh("d1010.hex", mem1010);
        $readmemh("d1011.hex", mem1011);
        $readmemh("d1100.hex", mem1100);
        $readmemh("d1101.hex", mem1101);
        $readmemh("d1110.hex", mem1110);
        $readmemh("d1111.hex", mem1111);
    end




    always_ff @(posedge clk or posedge rst) begin 
        if (rst) begin
            prev <= 2'b00;
            curr <= 2'b00;
            comb <= 4'b0000;
        end
        else begin
            prev <= curr;
            curr <= data_in;
        end
        
        comb <= prev | curr;

        if (addr<SIZE-1) begin
            addr <= addr+1;
        end
    end
    

    // Load hex file
    always_comb begin
        case (comb)    
            4'b0000: data_out = mem0000[addr]; // but addr needs to run from the beginning to the end in one cycle
            4'b0001: data_out = mem0001[addr];
            4'b0010: data_out = mem0010[addr];
            default: data_out = '0;
        endcase
    end
    
    always_ff @(posedge clk) begin
        if (rst) begin
            addr <= '0;
        end
        if (!rst) begin
            addr <= addr+1;
        end
    end


endmodule




